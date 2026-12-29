"""Bounded JSON handoff to an operator-selected existing agent, not an agent framework.

The host proposes data. It cannot grant policy or replace deterministic effect adapters.
The process is trusted operator code; this transport is NOT an OS security sandbox.
"""
from __future__ import annotations
import json
import os
from pathlib import Path
import re
import subprocess
import threading
import time

MAX_OUTPUT = 2 * 1024 * 1024
BASE_ENV = ('PATH', 'HOME', 'USERPROFILE', 'SYSTEMROOT', 'WINDIR', 'TEMP', 'TMP', 'TMPDIR', 'LANG', 'LC_ALL')


def invoke(root, config, request):
    argv = config.get('argv')
    if not config.get('approval_ref') or not isinstance(argv, list) or not argv or not all(isinstance(x, str) and x and '\x00' not in x for x in argv):
        raise ValueError('host requires an operator-approved argv list')
    if not Path(argv[0]).is_absolute() or not Path(argv[0]).is_file():
        raise ValueError('host executable must be an existing absolute file; no shell resolution')
    timeout = config.get('timeout_seconds', 180)
    if type(timeout) is not int or not 1 <= timeout <= 1800:
        raise ValueError('host timeout must be within 1..1800 seconds')
    names = config.get('env_allowlist', [])
    if not isinstance(names, list) or not all(isinstance(x, str) and re.fullmatch('[A-Za-z_][A-Za-z0-9_]*', x) for x in names):
        raise ValueError('host env_allowlist must contain environment names, not values')
    env = {key: os.environ[key] for key in (*BASE_ENV, *names) if key in os.environ}
    env['PYTHONIOENCODING'] = 'utf-8'
    encoded = json.dumps(request, ensure_ascii=False, allow_nan=False).encode('utf-8')
    if len(encoded) > MAX_OUTPUT:
        raise ValueError('host request exceeds 2 MiB')
    # A Windows launcher can leave handles to its redirected files open after
    # it exits. Drain both pipes together, bound the combined output in memory
    # and discard diagnostics immediately. No request or agent log goes to disk.
    deadline = time.monotonic() + timeout
    proc = subprocess.Popen(argv, cwd=Path(root).resolve(), env=env, shell=False,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            bufsize=0)
    response = bytearray()
    total = 0
    limit = threading.Event()
    io_error = threading.Event()
    lock = threading.Lock()

    def send():
        try:
            with proc.stdin as stream:
                pending = memoryview(encoded)
                while pending:
                    sent = stream.write(pending)
                    if not sent:
                        raise OSError('short write')
                    pending = pending[sent:]
        except BrokenPipeError:
            # A host can fail, or answer, before consuming the full input.
            pass
        except OSError:
            io_error.set()

    def drain(stream, save):
        nonlocal total
        try:
            with stream:
                while chunk := stream.read(65536):
                    with lock:
                        total += len(chunk)
                        if total > MAX_OUTPUT:
                            limit.set()
                            return
                        if save:
                            response.extend(chunk)
        except OSError:
            io_error.set()

    workers = [
        threading.Thread(target=drain, args=(proc.stdout, True), daemon=True),
        threading.Thread(target=drain, args=(proc.stderr, False), daemon=True),
        threading.Thread(target=send, daemon=True),
    ]
    try:
        for worker in workers:
            worker.start()
        while proc.poll() is None or any(item.is_alive() for item in workers):
            if limit.is_set() or io_error.is_set():
                break
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError('agent host exceeded configured deadline')
            limit.wait(min(0.02, remaining))
    finally:
        if proc.poll() is None:
            proc.kill()
        proc.wait(timeout=5)
        stop = time.monotonic() + 1
        for worker in workers:
            if worker.ident is not None:
                worker.join(max(0, stop - time.monotonic()))
    if limit.is_set():
        raise ValueError('agent output exceeds 2 MiB')
    if io_error.is_set() or proc.returncode != 0:
        raise RuntimeError('agent host failed, diagnostics discarded')
    result = json.loads(response.decode('utf-8'))
    if not isinstance(result, dict):
        raise ValueError('host response must be a JSON object')
    return result
