#!/usr/bin/env python3
"""Bind the current Catalog release goal to exact revisions and published inputs.

Historical self-consistency is insufficient: the selected newest revisions must
actually contain the declared release images. Native workload acceptance stays
separate from this publication contract.
"""
import json
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
IMAGE = re.compile(r'^\s*image:\s*[\'\"]?(ghcr\.io/[^\s\'\"#]+)', re.M)
SHA = re.compile(r'[0-9a-f]{64}\Z')
STORAGE = {'amazon-ebs-storage', 'amazon-efs-storage', 'nfs-storage'}
VOLUME_ROOT = '/var/lib/pasturestack/volumes'


def storage_mount_errors(compose):
    """Docker plugin Mountpoint is in the HOST namespace, not container-only."""
    document = yaml.safe_load(compose)
    services = document.get('services', {}) if isinstance(document, dict) else {}
    errors = []
    if not services:
        return ['storage_services_missing']
    for name, config in services.items():
        matches = []
        for binding in config.get('volumes', []):
            if isinstance(binding, str):
                parts = binding.split(':')
                if len(parts) >= 2 and parts[1] == VOLUME_ROOT:
                    matches.append(parts)
        if len(matches) != 1 or matches[0] != [VOLUME_ROOT, VOLUME_ROOT, 'shared']:
            errors.append(name + ':host_plugin_volume_root_mismatch')
    return errors


def validate(root, goal, inventory):
    errors = []
    targets = goal.get('templates')
    if goal.get('schemaVersion') != 1 or not isinstance(targets, list) or not targets:
        return ['explicit_release_targets_required']
    locked = {item['reference']: item for item in inventory['images']}
    seen = set()
    for target in targets:
        name = target.get('template', '')
        revision = target.get('revision')
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name) or name in seen or type(revision) is not int:
            errors.append('invalid_or_duplicate_template'); continue
        seen.add(name)
        directory = root / 'infra-templates' / name
        revisions = [int(p.name) for p in directory.iterdir() if p.is_dir() and p.name.isdecimal()]
        if not revisions or max(revisions) != revision:
            errors.append(name + ':release_revision_not_current'); continue
        selected = directory / str(revision)
        images = set()
        for path in selected.glob('docker-compose.y*ml*'):
            compose = path.read_text(encoding='utf-8')
            images.update(IMAGE.findall(compose))
            if name in STORAGE:
                errors.extend(name + ':' + error for error in storage_mount_errors(compose))
        if not images or images != set(target.get('images', [])):
            errors.append(name + ':release_images_differ')
        secure = target.get('updatedImages', [])
        if not secure or not set(secure) <= images:
            errors.append(name + ':updated_image_goal_missing')
        for image in secure:
            item = locked.get(image, {})
            scan = item.get('vulnerabilityScan', {})
            evidence = [item.get('sbom', {}), scan.get('raw', {}), scan.get('effective', {})]
            if (item.get('publicationStatus') != 'published'
                    or not re.fullmatch(r'[0-9a-f]{40}', item.get('sourceCommit', ''))
                    or not re.fullmatch(r'sha256:[0-9a-f]{64}', item.get('manifestDigest', ''))
                    or item.get('publicationVerification', {}).get('anonymousReadback') is not True
                    or any(scan.get(key) != 0 for key in ('critical', 'high', 'secrets', 'applicableFixable'))
                    or any(not e.get('url', '').startswith('https://github.com/PastureStack/')
                           or not SHA.fullmatch(e.get('sha256', '')) for e in evidence)):
                errors.append(name + ':published_security_evidence_incomplete:' + image)
    return sorted(set(errors))


if __name__ == '__main__':
    failures = validate(ROOT, json.loads((ROOT / 'catalog-release.json').read_bytes()),
                        json.loads((ROOT / 'catalog-images.json').read_bytes()))
    if failures:
        raise SystemExit('\n'.join(failures))
    print('CATALOG_RELEASE_TARGETS_OK native_workload_acceptance=separate')
