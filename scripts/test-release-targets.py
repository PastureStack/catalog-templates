"""Negative controls for the stale-but-self-consistent Catalog failure."""
import copy
import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('targets', Path(__file__).with_name('check-release-targets.py'))
TARGETS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TARGETS)


class ReleaseTargets(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        image = 'ghcr.io/pasturestack/test:v1.0.2'
        path = self.root / 'infra-templates/test/2'
        path.mkdir(parents=True)
        (path / 'docker-compose.yml').write_text('services:\n  test:\n    image: ' + image + '\n')
        self.goal = {'schemaVersion': 1, 'templates': [{'template': 'test', 'revision': 2,
                      'images': [image], 'updatedImages': [image]}]}
        evidence = {'url': 'https://github.com/PastureStack/test/releases/download/v1.0.2/file', 'sha256': 'a' * 64}
        self.record = {'reference': image, 'sourceCommit': 'a' * 40, 'manifestDigest': 'sha256:' + 'b' * 64,
                       'publicationStatus': 'published', 'publicationVerification': {'anonymousReadback': True},
                       'sbom': evidence, 'vulnerabilityScan': {'critical': 0, 'high': 0, 'secrets': 0,
                       'applicableFixable': 0, 'raw': evidence, 'effective': evidence}}

    def check(self, goal=None, record=None):
        return TARGETS.validate(self.root, goal or self.goal, {'images': [record or self.record]})

    def test_exact_published_goal_passes(self):
        self.assertEqual(self.check(), [])

    def test_old_self_consistent_catalog_cannot_meet_new_goal(self):
        goal = copy.deepcopy(self.goal); goal['templates'][0]['revision'] = 3
        self.assertTrue(self.check(goal=goal))

    def test_older_image_in_new_revision_fails(self):
        (self.root / 'infra-templates/test/2/docker-compose.yml').write_text('image: ghcr.io/pasturestack/test:v1.0.1\n')
        self.assertTrue(self.check())

    def test_unpublished_or_unbound_or_missing_evidence_fails(self):
        for key, value in [('publicationStatus', 'pending'), ('manifestDigest', ''), ('sourceCommit', ''),
                           ('publicationVerification', {}), ('sbom', {})]:
            record = copy.deepcopy(self.record); record[key] = value
            with self.subTest(key=key): self.assertTrue(self.check(record=record))

    def test_actionable_or_secret_findings_block(self):
        for key in ('critical', 'high', 'secrets', 'applicableFixable'):
            record = copy.deepcopy(self.record); record['vulnerabilityScan'][key] = 1
            with self.subTest(key=key): self.assertTrue(self.check(record=record))

    def test_duplicate_or_missing_release_goal_fails(self):
        goal = copy.deepcopy(self.goal); goal['templates'] *= 2
        self.assertTrue(self.check(goal=goal))
        self.assertTrue(TARGETS.validate(self.root, {}, {'images': [self.record]}))

    def test_storage_mountpoint_is_identical_in_host_and_plugin(self):
        root = TARGETS.VOLUME_ROOT
        def compose(binding):
            return 'services:\n  storage:\n    volumes:\n    - ' + binding + '\n'
        self.assertEqual(TARGETS.storage_mount_errors(compose(root + ':' + root + ':shared')), [])
        for binding in ['/var/lib/rancher/volumes:' + root + ':shared',
                        root + ':' + root + ':ro', root + ':' + root,
                        root + ':/wrong:shared']:
            with self.subTest(binding=binding):
                self.assertTrue(TARGETS.storage_mount_errors(compose(binding)))

    def test_storage_mount_contract_cannot_be_omitted_or_duplicated(self):
        self.assertTrue(TARGETS.storage_mount_errors('services: {}'))
        self.assertTrue(TARGETS.storage_mount_errors('services:\n  storage: {}'))
        binding = TARGETS.VOLUME_ROOT + ':' + TARGETS.VOLUME_ROOT + ':shared'
        self.assertTrue(TARGETS.storage_mount_errors('services:\n  storage:\n    volumes:\n    - ' + binding + '\n    - ' + binding))


if __name__ == '__main__':
    unittest.main()
