# SEO 0.3.0

See [support matrix & activation](docs/SUPPORT-MATRIX.md) for qualified routes and live setup boundaries.

Independent SEO/AEO/GEO skill, CLI and local MCP tools for owned-site operations.
**Legion is not required.** Any agent/harness can use SEO directly; additional writing,
coding or design roles are optional conveniences, not runtime dependencies.

## What is implemented

Technical crawling and on-page evidence; GSC Search Analytics/inspection; GA4 organic
traffic, period-level users, key events and revenue; Bing reads and paginated per-URL
backlinks; provider-scoped rank/backlink snapshot comparisons; site policy; scheduled
read jobs with durable retries; evidence-based reports; reviewed repository-file changes
with idempotent apply, deployed-text verification, conflict checks and a reverse PR for rollback. TLS SMTP report delivery uses the
same independent runtime. Controlled DataForSEO
SERPs are an optional explicit-budget lane, not a requirement.

Optional restored Banana image helpers are included. HTML/PDF reports come from
`scripts/google_report.py`, which needs `weasyprint` and runs as its own script, not through
`seo.py`. Unlighthouse and SEOmator can be invoked as separately installed scanners. Paid
providers and external agent frameworks are optional. New integrations are disabled until configured.

## Acquisition methods

Search workflows now cover [free tools](references/tool-led-growth.md),
[AI citation-source opportunities](references/ai-search-2026.md),
[Google social/video discovery](references/google.md), plus
[product demonstrations, evergreen affiliates, curated listings & journalist research](references/off-page.md).
Reuse existing [operations](references/operations.md) for evidence, approval, deployment & outcomes.
[Review record](docs/TRANSCRIPT-REVIEW-2026-10-06.md) records sources & dispositions.
These are independent methods; no host framework or extra scheduler is required.

## Portfolio maintenance

`seo.py portfolio` discovers existing site workspaces and reports per-site readiness.
`seo.py workflow` connects the existing intervention ledger, content queue and selected
agent host into a resumable check/prepare/approve/apply/verify/follow-up loop. GitHub-backed
sites can publish up to ten reviewed source files and staged media in one PR, qualify the exact
commit's deployment and prepare a scoped reverse PR.

Start with [portfolio workflow](docs/PORTFOLIO-WORKFLOW.md). Host execution, standing
approval, repository submission and production merge are separate steps; the reverse PR
still needs its own merge. Site content changes must use the site's verified ownership
and normal publishing/deployment route.

See [migration coverage](docs/MIGRATION-COVERAGE.md) for original skill lineage,
[Codex host](docs/CODEX-HOST.md) for the optional proposal adapter, and
[server deployment receipts](docs/DEPLOYMENT-RECEIPTS.md) for existing hosting pipelines.

## Quick start

```sh
python /absolute/path/SEO/seo.py --help
python /absolute/path/SEO/seo.py runtime --install-deps
python /absolute/path/SEO/seo.py project --root /path/to/site setup --domain example.com --market IN --language en
python /absolute/path/SEO/seo.py doctor --root /path/to/site
```

The runtime setup is explicit and isolated. Credentials and property IDs are configured
separately. See [operations](docs/OPERATIONS.md) for Google access, schedules, portfolio
runs, content policy, examples and scope limitations.

## Plugin installation

**Claude Code:** add this repository as a marketplace, then install `seo@bogusyogi-seo`.
For a local checkout, the marketplace source is the absolute SEO directory. Pin a reviewed commit when installing (the repository has no releases or tags); native host installation
is distinct from authenticated access to your properties.

```text
/plugin marketplace add /absolute/path/SEO
/plugin install seo@bogusyogi-seo
```

**Codex/ChatGPT-compatible plugin hosts:** the package manifest is
`.codex-plugin/plugin.json`, with the skill under `skills/seo/` and a local MCP server
in `.mcp.codex.json`. Use the host's supported local/custom plugin installation flow.
This repository is not automatically published to an OpenAI directory by having a
manifest. Native-host installation must be smoke-tested in the actual host.

**Any other harness:** read `SKILL.md` and call the absolute `seo.py` entrypoint. No
plugin is necessary. The same scripts are used by the stdio MCP server.

Set `SEO_PROJECT_ROOTS` in the host environment to explicit absolute site roots,
separated by the OS path separator (`;` on Windows, `:` on Unix). Without this allowlist,
MCP tools cannot access a project. Five read-only tools expose access checks, collection,
reports, rank changes and backlink changes. Publication remains an explicitly authorized
CLI/host action, not an automatically trusted MCP write tool.

Plugin launchers use `python3`; on a Windows host that only exposes `python` or `py -3`,
override the MCP command in that host to the installed interpreter. No framework-specific
runtime is needed. The core needs Python 3.10+.

## State and compatibility

New per-site state is `.seo/`. Historical `.legion/seo/` is read only as a backwards
compatibility location, never as a dependency. `seo.py migrate-state --root SITE` copies
and verifies it while preserving the original. Google config migrates by new writes into
`~/.config/seo` with a read fallback to the older `~/.config/claude-seo`.

## Verify

Run `gate preflight .` to verify config, Python discovery, closure, compilation & a clean Git archive of the selected revision. Gate uses uv with Python 3.13. The core still runs on Python 3.10. Repository closure on 3.10 needs `tomli`. For direct offline checks on a committed revision use these commands.

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
python scripts/seo_closure.py --json
python -m compileall -q scripts hooks extensions seo.py
python scripts/qualify_package.py  # Tests committed HEAD as a clean archive
```

Tests cover deterministic and mocked integration behavior. Live-provider access,
live deployment qualification, scheduler activation and search outcomes are
separate qualification. This is not a claim that every site is already on autopilot.

Origin: copied from `Orthic-Labs/legion` at
`a4eaaa223c284ab81641c4283903648a2a8c1f14`. This is an extraction, not a GitHub fork: the
history starts at the extraction commit. It includes material derived from
AgriciDaniel/claude-seo (MIT, copyright 2026 agricidaniel); that notice is kept in
[licenses/claude-seo-MIT.txt](licenses/claude-seo-MIT.txt).

Licence: Orthic Labs Source Use License v1.0, effective July 26, 2026, copyright © 2026
Damned Ventures LLC. Source available, not open source; see [LICENSE](LICENSE). Inherited
third-party components keep their own licenses. See [notices](docs/THIRD_PARTY_NOTICES.md) and [donor review](docs/DONOR-REVIEW.md).

See [operational integration](docs/INTEGRATIONS.md) for the publication, SMTP, SERP and history
contracts, and [PR reconciliation](docs/RECONCILIATION-2026-09-17.md) for the disposition
of the two overlapping repair branches. No companion framework is required.
