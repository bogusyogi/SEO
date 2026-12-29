"""Archive qualification must compare canonical roots without accepting other sites."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
from qualify_package import validate_discovery, archive_revision
from seo_closure import gate_faults


class PackagePathTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.site = self.root / 'site'
        self.site.mkdir()
        (self.root / 'intermediate').mkdir()
        self.result = {'status': 'ok', 'roots': [str(self.site)]}

    def test_package_checks_cannot_be_dropped_or_narrowed(self):
        gate = Path(__file__).resolve().parents[1].joinpath('.gate.toml').read_text(encoding='utf-8')
        self.assertEqual(gate_faults(gate), [])
        for stale in ('', gate.replace('test_*.py', 'test_seo_kernel.py'),
                      gate.replace('reads_commit = true', 'reads_commit = false'),
                      gate.replace('id = "seo-tests"', 'id = "seo-tests"\nsystems = ["linux"]'),
                      gate.replace('scripts/qualify_package.py', 'scripts/seo_closure.py')):
            self.assertTrue(gate_faults(stale))

    def test_qualification_checks_the_selected_tree_or_fails(self):
        self.assertEqual(archive_revision({}), 'HEAD')
        self.assertEqual(archive_revision({'GATE_COMMIT': 'a' * 40}), 'a' * 40)
        for revision in ('', 'HEAD', 'deadbeef', 'a' * 39, '--all'):
            with self.assertRaises(ValueError):
                archive_revision({'GATE_COMMIT': revision})

    def test_canonical_root_passes(self):
        validate_discovery(self.result, self.site)

    def test_expected_path_alias_is_resolved(self):
        alias = self.root / 'intermediate' / '..' / 'site'
        self.assertNotEqual(str(alias), str(self.site))
        validate_discovery(self.result, alias)

    def test_incomplete_wrong_or_extra_roots_remain_rejected(self):
        cases = [
            {'status': 'partial', 'roots': [str(self.site)]},
            {'status': 'ok', 'roots': [str(self.root / 'other')]},
            {'status': 'ok', 'roots': [str(self.site), str(self.site)]},
            {'status': 'ok', 'roots': []},
        ]
        for result in cases:
            with self.subTest(result=result), self.assertRaises(AssertionError):
                validate_discovery(result, self.site)

    def test_noncanonical_returned_root_is_not_silently_accepted(self):
        alias = self.root / 'intermediate' / '..' / 'site'
        with self.assertRaises(AssertionError):
            validate_discovery({'status': 'ok', 'roots': [str(alias)]}, self.site)


if __name__ == '__main__':
    unittest.main()
