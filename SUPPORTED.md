<!-- SPDX-License-Identifier: MIT -->

# Supported Catalog Entries

The current catalog tree intentionally exposes only the entries below. Removal
from the current tree does not delete upstream history; it prevents unreviewed
or out-of-scope templates from being presented as deployable software.

| Entry | Type | Version | Image policy | Release state |
|---|---|---|---|---|
| PastureStack Native | Project template | v0.3.0 | Composes only reviewed, semantic-versioned infrastructure entries | Clean single-host provisioning and restart passed; restored-data validation pending |
| PastureStack Container Schedule | Infrastructure scheduling service | v0.6.3 | container-cron:v0.6.3 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack System Image Preloader | Infrastructure image-cache service | v0.3.5 | system-image-preloader:v0.3.5 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Amazon ECR Credential Sync | Infrastructure registry service | v3.1.7 | ecr-credential-sync:v3.1.7 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| Metadata Healthcheck | Infrastructure stack | v0.3.23 | metadata-healthcheck:v0.3.23 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Network Services | Infrastructure system stack | v0.3.15 | internal-dns:v0.17.17; metadata-service:v0.10.9; network-plugin-manager:v0.8.26 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Network Diagnostics | Infrastructure diagnostics service | v0.2.3 | network-diagnostics-agent:v0.2.2; network-diagnostics-service:v0.2.2 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Network Policy Manager | Infrastructure network-policy agent | v0.3.6 | network-policy-manager:v0.3.4 with qualified Ubuntu runtime backports | Exact publication and runtime evidence is in catalog-images.json; managed-host upgrade and rollback remain separate |
| PastureStack IPsec Overlay | Infrastructure network driver | v0.3.16 | ipsec-vxlan-overlay-network:v0.14.46 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Windows ECR Credential Sync | Windows infrastructure registry service | v3.1.2 | Public PastureStack GHCR Windows image with an explicit version tag | Source tests, cross-compilation, PE, license, anonymous distribution, and vulnerability gates passed; Windows-host runtime pending |
| PastureStack Windows Network Services | Windows infrastructure Metadata and DNS stack | v0.3.0 | Two public PastureStack GHCR Windows images with explicit version tags | Source tests, cross-compilation, PE, license, anonymous distribution, and vulnerability gates passed; Windows-host runtime pending |
| PastureStack Windows Container Networking | Windows NAT and transparent network-driver definition | v0.1.2 | pod-pause-image:v3.0.6 for its existing Linux sandbox role; Windows restrictions remain | Exact publication evidence is in catalog-images.json; this does not qualify a new Windows-host runtime matrix |
| PastureStack Layer 2 Flat Network | Optional infrastructure network driver | v0.3.10 | ipsec-vxlan-overlay-network:v0.14.46 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| Resource Scheduler | Infrastructure scheduling agent | v0.8.26 | resource-scheduler:v0.8.26 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Route 53 DNS Sync | Infrastructure external-DNS agent | v0.8.2 | external-dns-sync:v0.8.2 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Amazon EBS Storage | Infrastructure block-storage driver | v0.11.3 | ebs-storage-driver:v0.11.2 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. Revision 5 uses matching host/container volume roots; earlier revisions remain available. |
| PastureStack Amazon EFS Storage | Infrastructure shared-storage driver | v0.11.3 | efs-storage-driver:v0.11.2 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. Revision 5 uses matching host/container volume roots; earlier revisions remain available. |
| PastureStack NFS Storage | Infrastructure storage driver | v0.11.3 | nfs-storage-driver:v0.11.2 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. Revision 5 uses matching host/container volume roots; earlier revisions remain available. |
| PastureStack Secret Volume | Infrastructure secret-volume driver | v0.1.5 | secrets-flexvolume-plugin:v0.2.3 with qualified Ubuntu runtime backports | Exact publication and runtime evidence is in catalog-images.json; managed-host upgrade and rollback remain separate |
| PastureStack Vault Volume | Infrastructure Vault token-volume driver | v0.2.5 | secrets-flexvolume-plugin:v0.2.3; vault-secrets-bridge:v0.1.4 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack Per-Host Subnet Network | Optional infrastructure network driver | v0.3.8 | ipsec-vxlan-overlay-network:v0.14.46 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |
| PastureStack VXLAN Overlay Network | Optional infrastructure network driver | v0.3.9 | ipsec-vxlan-overlay-network:v0.14.46 | Published immutable artifacts; original producer SBOM and scan evidence in catalog-images.json. Native environment acceptance is recorded separately. |

Deployable image references contain semantic version tags only. A published
version tag must never be replaced. Manifest digests are retained only in the
corresponding GitHub Release verification evidence; they are not placed in
Catalog, Compose, API, or user-interface values.

Catalog `v0.3.18` adds the numeric revisions listed above and preserves all
previously published revisions. Each updated image has its own producer,
manifest digest, runtime SBOM and vulnerability evidence in `catalog-images.json`.
Component publication and Catalog validation are distinct from managed-host
upgrade and rollback acceptance; the historical evidence below retains its
original version and scope.

## Historical acceptance evidence

The sections below preserve earlier environment and feature acceptance context.
They do not claim that those older image versions are the current defaults or
that a new artifact has already passed an environment's upgrade/rollback. The
table above and `catalog-images.json` are the current version and artifact record.

## PastureStack Native evidence

The project template references only the four enabled PastureStack
infrastructure entries. It retains the established system-stack instance names
needed by the compatible control plane while every template identifier resolves
through the `pasturestack` Catalog ID. On an isolated clean Server candidate,
the node agent became active, all four system stacks became healthy, all six
expected system images were verified, a workload served HTTP, the workload
recovered after a container restart, and cleanup completed. A restored-data
startup, complete multi-host provisioning, project-template upgrade, and
rollback gate remain required before production approval.

## PastureStack Container Schedule evidence

- Image: `ghcr.io/pasturestack/container-cron:v0.6.0`
- Source: [`PastureStack/container-cron@8645472791ebbc9f78628af716e061139554fb38`](https://github.com/PastureStack/container-cron/tree/8645472791ebbc9f78628af716e061139554fb38)
- Release: [`v0.6.0`](https://github.com/PastureStack/container-cron/releases/tag/v0.6.0)
- License: Apache-2.0 for the project; Ubuntu and bundled Go dependencies
  retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH and 0 CRITICAL findings with Trivy 0.70.0
- Runtime gate: scheduled start and stop actions passed against Docker 29.4
  with no residual test containers

The service is global and requires read-write access to the host Docker socket.
It does not request privileged mode or publish a host port. The Catalog card
uses only the immutable semantic version tag; the release digest is retained
as internal verification evidence and is not exposed in Compose or the UI.

## PastureStack System Image Preloader evidence

- Image: `ghcr.io/pasturestack/system-image-preloader:v0.3.0`
- Source: [`PastureStack/system-image-preloader@150c78dbdb3f487a7003c83339cca5b76dde97f4`](https://github.com/PastureStack/system-image-preloader/tree/150c78dbdb3f487a7003c83339cca5b76dde97f4)
- Release: [`v0.3.0`](https://github.com/PastureStack/system-image-preloader/releases/tag/v0.3.0)
- License: Apache-2.0 for the project; Ubuntu, Docker CLI, `yq`, `gomplate`,
  and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH and 0 CRITICAL findings with Trivy 0.70.0
- Runtime gate: mock metadata, environment, and Catalog APIs resolved a
  Compose image, and the service cached that semantic tag through a real Docker
  socket without residual test resources

The service is global and start-once. It requires read-write access to the host
Docker socket, receives scoped compatibility API credentials, and optionally
reads a host Docker client configuration for private registries. Privileged
mode is disabled by default. Image pulls and CPU waits are bounded, and the
Catalog card never exposes a manifest digest.

## PastureStack Network Diagnostics evidence

Catalog version `1` remains available for already-installed stacks and retains
the reviewed `v0.2.0` agent and service image tags. At that review, version `2`
became the default and added localized questions without changing those tags.

- Agent image: `ghcr.io/pasturestack/network-diagnostics-agent:v0.2.0`
- Agent source: [`PastureStack/network-diagnostics-agent@01f8eefa4db9735a084e6470d814aaef4722e924`](https://github.com/PastureStack/network-diagnostics-agent/tree/01f8eefa4db9735a084e6470d814aaef4722e924)
- Agent release: [`v0.2.0`](https://github.com/PastureStack/network-diagnostics-agent/releases/tag/v0.2.0)
- Service image: `ghcr.io/pasturestack/network-diagnostics-service:v0.2.0`
- Service source: [`PastureStack/network-diagnostics-service@b3e1af66e91c4d04df20d59241262a5ba1655ece`](https://github.com/PastureStack/network-diagnostics-service/tree/b3e1af66e91c4d04df20d59241262a5ba1655ece)
- Service release: [`v0.2.0`](https://github.com/PastureStack/network-diagnostics-service/releases/tag/v0.2.0)
- License: the agent retains inherited Apache-2.0 source and history. Apache-2.0 applies to the new service root commit only; historical upstream service source and history are excluded because that repository has no repository-level license.
- Reviewed: 2026-07-25
- Vulnerability gate: both images have 0 HIGH, 0 CRITICAL, and 0 detected image secrets with Trivy 0.70.0.
- Runtime gate: a real agent uploaded a bounded host summary to an authenticated service; summary, ZIP creation, download, deletion, persistence across restart, Traditional Chinese response selection, health, and cleanup passed with zero restarts.
- Distribution gate: both immutable version tags are public and anonymous manifest access passed.

The agent sends only aggregate counters and a token-derived pseudonymous host
identifier. It runs globally without root, privileged mode, host PID or network
namespaces, Linux capabilities, or a container-engine socket. The service runs
as UID/GID `65532:65532` from a shell-free image, uses a stack-owned volume,
and requires the shared deployment token for all snapshot and bundle APIs. The
Catalog publishes port `8091` by default to avoid the control-plane port.

## PastureStack Network Policy Manager evidence

Catalog version `1` remains available for already-installed stacks and retains
the reviewed `v0.3.1` image tag. Version `2` was the default metadata revision
at the time of that validation.

- Image: `ghcr.io/pasturestack/network-policy-manager:v0.3.1`
- Source: [`PastureStack/network-policy-manager@dfcfc9e22126208587176130d9e6279245d502ba`](https://github.com/PastureStack/network-policy-manager/tree/dfcfc9e22126208587176130d9e6279245d502ba)
- Release: [`v0.3.1`](https://github.com/PastureStack/network-policy-manager/releases/tag/v0.3.1)
- Upstream: [`rancher/network-policy-manager`](https://github.com/rancher/network-policy-manager)
- License: Apache-2.0 for the project; Ubuntu, nftables, and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH and 0 CRITICAL findings with Trivy 0.70.0
- Runtime gate: five consecutive two-host runs passed baseline connectivity, default deny, directed TCP/8080 allow, rollback, temporary-credential removal, and temporary-stack removal
- Stability gate: both agents remained ready with zero failures and zero restarts after the repeated lifecycle

The agent coalesces established sidekick service aliases that share a service
identifier while rejecting conflicting workload views. It owns only
`table inet pasturestack_policy`, updates it atomically, preserves
last-known-good rules during bounded Metadata failures, and removes only that
table during a graceful Catalog removal. It uses host networking and
`NET_ADMIN`, drops every other capability, and does not require privileged
mode, host PID, a container-engine socket, host filesystem mounts, API
credentials, or secret input.

## Resource Scheduler evidence

- Image: `ghcr.io/pasturestack/resource-scheduler:v0.8.19`, Catalog version `5`
- Source: [`PastureStack/resource-scheduler@d1720ddb65a285ed615f1461ccb44e50c2ad67a7`](https://github.com/PastureStack/resource-scheduler/tree/d1720ddb65a285ed615f1461ccb44e50c2ad67a7)
- Release: [`v0.8.19`](https://github.com/PastureStack/resource-scheduler/releases/tag/v0.8.19)
- License: Apache-2.0 for the project; Ubuntu and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-10-20
- Vulnerability gate: Trivy 0.74.0, 0 HIGH/CRITICAL, 0 vendor-fixed findings, 0 secrets; 4 LOW and 47 MEDIUM findings remain vendor-unfixed and `under_investigation`
- Provenance: official release SHA256SUMS, SBOM and runtime image GitHub attestations verified against the exact release commit, tag, and release workflow; manifest and SBOM hashes are recorded in `catalog-images.json`
- Packaged-health gate: UID/GID `10001:10001`, port 80 capability, readiness 200, dependency failure 503, liveness 200, and zero container restarts using run-owned CI fixtures without volumes

This publication evidence does not qualify a managed-system upgrade or rollback.
Historical `v0.8.15` production evidence remains specific to that version: it
stayed healthy for more than four minutes with `start_count=1`; the replaced
build had reached `start_count=110`.

The functional runtime passed race-enabled tests, source and license gates,
reproducible binary and image builds, non-root execution, public version-tag
pull, and a live Metadata contract. Tests cover idempotent retries of a
workload's own host-port reservation and reject reservations owned by another
workload. Version `v0.8.15` restores the established behavior of retrying a
transient Metadata long-poll timeout instead of terminating the scheduler.
Complete multi-host scheduler upgrade, rollback, and restored-data behavior
remain integrated release-candidate gates.

## PastureStack Route 53 DNS Sync evidence

- Image: `ghcr.io/pasturestack/external-dns-sync:v0.8.0`
- Source: [`PastureStack/external-dns-sync@dacc0bfceb633ed69a7df9b7612c11d4f72179eb`](https://github.com/PastureStack/external-dns-sync/tree/dacc0bfceb633ed69a7df9b7612c11d4f72179eb)
- Release: [`v0.8.0`](https://github.com/PastureStack/external-dns-sync/releases/tag/v0.8.0)
- Upstream: [`rancher-archives/external-dns`](https://github.com/rancher-archives/external-dns)
- License: Apache-2.0 for the project; Ubuntu and vendored Go dependencies
  retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with Trivy 0.70.0
- Runtime gate: a loopback Route 53-compatible fixture passed A-record and
  ownership-TXT creation, address update, manual restart, complete owned-record
  removal, dependency health, API authentication, and secret-redaction checks

The runtime executes as UID/GID `10001:10001` without privileged mode, host
networking, a Docker socket, or writable host storage. It registers only the
Route 53 provider. Existing DNS policy labels remain readable as bounded
compatibility identifiers, while neutral PastureStack labels take precedence.
The Catalog card does not expose the isolated-test endpoint override and uses
only the semantic release tag.

## PastureStack Amazon EBS Storage evidence

- Image: `ghcr.io/pasturestack/ebs-storage-driver:v0.10.0`
- Source: [`PastureStack/storage-plugins@38fa6f717c02b630777f3005fd813cb2179bf7ea`](https://github.com/PastureStack/storage-plugins/tree/38fa6f717c02b630777f3005fd813cb2179bf7ea)
- Release tag: [`v0.10.0`](https://github.com/PastureStack/storage-plugins/releases/tag/v0.10.0)
- License: Apache-2.0 for the project; Ubuntu, AWS CLI, filesystem tools,
  and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with
  Trivy 0.70.0
- Runtime gates: anonymous public pull; version and initialization smoke;
  existing-volume create contract; invalid identifier rejection; and
  provisioning rejection while the explicit opt-in is disabled

Existing EBS volumes are the safe default. Cloud creation, formatting,
detachment, and deletion are unavailable unless an operator explicitly enables
cloud provisioning. Newly provisioned volumes request encryption by default.
The driver validates identifiers and mount paths and uses IMDSv2 when it must
discover a region. A live AWS attach, mount, restart, detach, and deletion
lifecycle remains required before declaring cloud provisioning production
ready.

## PastureStack Amazon EFS Storage evidence

- Image: `ghcr.io/pasturestack/efs-storage-driver:v0.10.0`
- Source: [`PastureStack/storage-plugins@38fa6f717c02b630777f3005fd813cb2179bf7ea`](https://github.com/PastureStack/storage-plugins/tree/38fa6f717c02b630777f3005fd813cb2179bf7ea)
- Release tag: [`v0.10.0`](https://github.com/PastureStack/storage-plugins/releases/tag/v0.10.0)
- License: Apache-2.0 for the project; Ubuntu, AWS CLI, the NFS client, and
  bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with
  Trivy 0.70.0
- Runtime gates: anonymous public pull; version and initialization smoke;
  existing-filesystem create contract; invalid identifier rejection; and
  provisioning rejection while the explicit opt-in is disabled

Existing EFS filesystems are the safe default. Cloud provisioning requires an
explicit subnet and security-group identifier in addition to the opt-in flag.
The driver does not create a security group and never adds unrestricted NFS
ingress. Initialization does not contact a cloud API, so the global service can
remain stable on non-AWS hosts. A live AWS mount, restart, mount-target, and
deletion lifecycle remains required before declaring cloud provisioning
production ready.

## PastureStack NFS Storage evidence

- Image: `ghcr.io/pasturestack/nfs-storage-driver:v0.10.0`
- Source: [`PastureStack/storage-plugins@38fa6f717c02b630777f3005fd813cb2179bf7ea`](https://github.com/PastureStack/storage-plugins/tree/38fa6f717c02b630777f3005fd813cb2179bf7ea)
- Release tag: [`v0.10.0`](https://github.com/PastureStack/storage-plugins/releases/tag/v0.10.0)
- License: Apache-2.0 for the project; Ubuntu, the NFS client, and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-24
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with Trivy 0.70.0
- Runtime gates: anonymous public pull; Catalog deployment on two active hosts;
  control-plane Volume creation; NFS v3 mount, write/read, unmount, and removal
  against a real server export; 60-second zero-restart stability

The default removal policy is `retain`. An explicit `purge` deletes only a
validated subdirectory owned by the driver. Direct export references remain
externally managed and are retained even when a caller requests a purge.
The production acceptance workload and its Volume were removed without
residual data, while the healthy global driver stack remained deployed.
Complete multi-host upgrade and rollback remain release-candidate gates.

## PastureStack Secret Volume evidence

Catalog version `1` remains available for already-installed stacks and retains
the reviewed `v0.1.1` image tag. Version `2` was the default metadata revision
at the time of that validation.

- Image: `ghcr.io/pasturestack/secrets-flexvolume-plugin:v0.1.1`
- Source: [`PastureStack/secrets-flexvolume-plugin@6f0d6ed72a37ad9b8169a355e9bcb99472acb7fe`](https://github.com/PastureStack/secrets-flexvolume-plugin/tree/6f0d6ed72a37ad9b8169a355e9bcb99472acb7fe)
- Release: [`v0.1.1`](https://github.com/PastureStack/secrets-flexvolume-plugin/releases/tag/v0.1.1)
- Upstream: [`rancher/secrets-flexvol`](https://github.com/rancher/secrets-flexvol)
- License: Apache-2.0 for the project; Ubuntu, the Go toolchain, CA
  certificates, and bundled dependencies retain their upstream licenses and
  notices
- Reviewed: 2026-07-25
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with
  Trivy 0.70.0
- Runtime gates: signed-envelope verification, RSA-OAEP-SHA256 unwrap,
  HMAC-SHA256 authentication, AES-256-GCM decryption, read-only UID/GID modes,
  multiple consumers, final-unmount cleanup, readiness, anonymous pull, and
  restricted-container startup

The driver exposes Docker Volume Plugin API v1 under the
`pasturestack-secret-volume` name. It retrieves only the encrypted records
authorized by the opaque volume token and materializes them in a bounded
`tmpfs` with `nodev`, `nosuid`, and `noexec`. The service drops all
capabilities before adding only `SYS_ADMIN` for the memory-backed mount. It
does not request privileged mode, host networking, a host PID namespace, a
container-engine socket, or unrestricted host storage. The Catalog health
strategy reports faults without automatically recreating the container and
disturbing active mounts. A complete two-host, Catalog-created secret workload
lifecycle remains required before production approval.

## PastureStack Vault Volume evidence

- Bridge image:
  `ghcr.io/pasturestack/vault-secrets-bridge:v0.1.1`
- Bridge source:
  [`PastureStack/vault-secrets-bridge@fd63a1153aa7556ba21f8099785508ff3e693c4d`](https://github.com/PastureStack/vault-secrets-bridge/tree/fd63a1153aa7556ba21f8099785508ff3e693c4d)
- Bridge release:
  [`v0.1.1`](https://github.com/PastureStack/vault-secrets-bridge/releases/tag/v0.1.1)
- Driver image:
  `ghcr.io/pasturestack/secrets-flexvolume-plugin:v0.2.0`
- Driver source:
  [`PastureStack/secrets-flexvolume-plugin@65bccd483d06968af445f4075a65ceff5fe26806`](https://github.com/PastureStack/secrets-flexvolume-plugin/tree/65bccd483d06968af445f4075a65ceff5fe26806)
- Driver release:
  [`v0.2.0`](https://github.com/PastureStack/secrets-flexvolume-plugin/releases/tag/v0.2.0)
- License: Apache-2.0 for both projects; Ubuntu, the Go toolchain, CA
  certificates, and bundled dependencies retain their upstream licenses and
  notices
- Reviewed: 2026-07-25
- Vulnerability gate: both images have 0 HIGH, 0 CRITICAL, and 0 detected image
  secrets with Trivy 0.70.0
- Runtime gates: real Vault response wrapping and unwrap, RSA-PSS host
  authentication, policy allowlisting, replay rejection, `0400` non-root Secret
  input, read-only token materialization, driver restart recovery, final
  accessor revocation, anonymous pulls, and exact cleanup

The issuing token is selected from an existing platform Secret and mounted
read-only into the unprivileged bridge. It is never inserted into Compose
environment values or command-line arguments. The global driver drops all
capabilities before adding only `SYS_ADMIN`, `CHOWN`, and `FOWNER`; it does not
use privileged mode, host networking, a host PID namespace, or a
container-engine socket. Health faults are reported with `strategy: none` so a
temporary Vault outage does not create a restart loop or disturb active mounts.

## Retired Kubernetes template

The Rancher-era Kubernetes template is intentionally absent from the current
catalog. It coupled Kubernetes 1.12, etcd 2.3, Docker-shim, Helm 2, and several
compatibility services, so replacing only the Kubernetes image would create a
broken and unsafe deployment. Git history preserves the former definitions for
migration analysis. New deployments must use a current Kubernetes bootstrap
path; the maintained `kubernetes-package` repository supplies current component
binaries but is not a drop-in Rancher Compose stack.

## PastureStack Windows infrastructure evidence

The three Windows entries restore only the official upstream Windows
infrastructure intents. No third-party application template is included.

- ECR Credential Sync:
  `ghcr.io/pasturestack/ecr-credential-sync-windows:v3.1.2`
  from [`PastureStack/ecr-credential-sync@665f944673612dd7d968acf8bf4ebb9d79ec26bb`](https://github.com/PastureStack/ecr-credential-sync/tree/665f944673612dd7d968acf8bf4ebb9d79ec26bb)
- Internal DNS:
  `ghcr.io/pasturestack/internal-dns-windows:v0.17.12`
  from [`PastureStack/internal-dns@f015f6350f54348ce644d72c3ec365e5e6547e73`](https://github.com/PastureStack/internal-dns/tree/f015f6350f54348ce644d72c3ec365e5e6547e73)
- Metadata Service:
  `ghcr.io/pasturestack/metadata-service-windows:v0.9.12`
  from [`PastureStack/metadata-service@bca01d1a3e23605a8a42df06caea5df565cc64e3`](https://github.com/PastureStack/metadata-service/tree/bca01d1a3e23605a8a42df06caea5df565cc64e3)
- Selector-only schema placeholder:
  `ghcr.io/pasturestack/pod-pause-image:v3.0.2`
  from [`PastureStack/pod-pause-image@5e2297df9dcdfc1f41109609088144301faa7a49`](https://github.com/PastureStack/pod-pause-image/tree/5e2297df9dcdfc1f41109609088144301faa7a49)
- License: MIT for the new template files; Apache-2.0 for the listed service
  sources and images. Microsoft Nano Server and bundled dependencies retain
  their own license terms and notices.
- Reviewed: 2026-07-26
- Source gate: all three services passed their source tests and Windows
  `amd64` cross-compilation; the resulting executables were inspected as
  64-bit Windows console PE files.
- Vulnerability gate: all three source release trees have 0 HIGH, 0 CRITICAL,
  and 0 detected secrets with Trivy 0.72.0.
- Distribution gate: every Windows semantic tag is public and passed anonymous
  manifest and configuration access.

The Windows images use the Windows Server 2022 (`ltsc2022`) container ABI and
are selected only by the `io.rancher.host.os=windows` compatibility scheduler
label. The container-networking entry retains one historical selector value
solely because existing Windows agents consume it as a protocol identifier;
it is documented in the template and is not displayed as product branding.
No Windows host was available for an end-to-end container, Metadata, DNS, ECR,
NAT, or transparent-networking lifecycle. All three entries therefore remain
release candidates and must not be represented as Windows-runtime accepted.

## Alternative network driver evidence

All three optional network entries use
`ghcr.io/pasturestack/ipsec-vxlan-overlay-network:v0.14.26`, whose source,
license, vulnerability, and public-distribution evidence is recorded below.
The same immutable image bundles:

- [`PastureStack/flat-cni-ipam@047eb2ffc5a985810fbc8a9a25150698facc6ae6`](https://github.com/PastureStack/flat-cni-ipam/tree/047eb2ffc5a985810fbc8a9a25150698facc6ae6)
  as release `v0.1.3`;
- [`PastureStack/per-host-subnet@babe7d7f2b7f67a18883b9ed99d17483c8854315`](https://github.com/PastureStack/per-host-subnet/tree/babe7d7f2b7f67a18883b9ed99d17483c8854315)
  as release `v0.2.7`;
- [`PastureStack/host-local-cni-ipam@e79e1721f78a9579145cd89d8ad5083ae24633f5`](https://github.com/PastureStack/host-local-cni-ipam/tree/e79e1721f78a9579145cd89d8ad5083ae24633f5)
  as release `v0.1.3`.

On an isolated Linux network namespace, the packaged Layer 2 path created a
bridge, preserved the interface address and default route, assigned a workload
address, installed the link-local Metadata route, and removed the workload
interface. The packaged Per-Host path allocated and released a host-local
address, reconciled a remote subnet through a host gateway with protocol 99 and
priority 45160, and maintained only its dedicated
`pasturestack-no-host-nat` IP set.

The VXLAN entry reuses the reviewed network image's dedicated VXLAN startup
path. Two isolated privileged nodes established UDP VXLAN forwarding entries
and exchanged overlay traffic. VXLAN does not encrypt traffic, requires UDP
port `4789` across participating hosts, and is not installed by the default
project template.

The Layer 2 template leaves automatic physical-interface bridge setup disabled
by default. The Per-Host template requires a unique
`io.pasturestack.network.per-host-subnet.subnet` label on every participating
host. None of the optional drivers is installed by the default project
template.
Clean multi-VM deployment, upgrade, rollback, and coexistence testing remain
release-candidate gates.

## Metadata Healthcheck evidence

- Image: `ghcr.io/pasturestack/metadata-healthcheck:v0.3.16`
- Source: [`PastureStack/metadata-healthcheck@df38ca1c4712ba4919c73fb329d87a1940b6970f`](https://github.com/PastureStack/metadata-healthcheck/tree/df38ca1c4712ba4919c73fb329d87a1940b6970f)
- License: Apache-2.0 for the project; operating-system and bundled packages retain their upstream licenses
- Reviewed: 2026-07-26
- Vulnerability gate: 0 HIGH and 0 CRITICAL findings with Trivy 0.70.0
- Secret gate: 0 image-secret findings with Trivy 0.70.0
- Distribution gate: public GHCR and unauthenticated semantic-version-tag pull passed
- Component integration: link-local Metadata, long polling, HAProxy configuration and socket, credential compatibility, event reporting, TCP readiness, and stdout/stderr stream separation passed

At that review, this entry was a release candidate. Version `v0.3.16` kept the
established link-local default from `v0.3.15` and routed lifecycle messages to
standard output while reserving standard error for actual failures. A fresh
multi-host upgrade, rollback, and complete infrastructure-stack removal had not
yet been accepted for that version.

## PastureStack Network Services evidence

The current directory is `14` (`v0.3.12`), using NPM `v0.8.25`, Metadata
`v0.10.7`, and DNS `v0.17.14`. Exact new identities and raw scan
counts are recorded above and in `catalog-images.json`; GitHub release
`immutable=false` is distinct from the recorded OCI digest. The directory
`9`/`10` evidence below is historical and is not acceptance of directory `14`.

Directory `10` is the Network Services `v0.3.8` candidate and changes only
Network Plugin Manager to published `v0.8.22` for legacy/current CNI configuration
convergence. Metadata Service `v0.9.11`, Internal DNS `v0.17.11`, every Catalog
question, firewall selection, shared volume, and sidekick relationship are
identical to directory `9`. Its official
[`Release run`](https://github.com/PastureStack/network-plugin-manager/actions/runs/37563498266)
published manifest
`sha256:63eebc25b5795bd0dce56630841b4d33b4aa657f446c63ae8978c37357bb030a`
from source commit `7b0920aa0c8f3b2c009c9c47c94c4d21b77c7077`. The
SSH-signed annotated tag is GitHub-verified. Anonymous registry readback and
the checksummed official image SBOM agree on that source and the linux/amd64
image. Trivy `0.74.0` downloaded its vulnerability DB at
`2026-10-07T02:47:02Z`; the actual runtime log reports zero Alpine and Go
binary vulnerabilities, with the all-severity and secret gate passing.
CycloneDX generation separately disables security scanning, so an empty SBOM
vulnerability array is not the scan evidence. The database's built `UpdatedAt`
was not published; only its observed download time is recorded. Exact-image
managed QA upgrade and rollback remain separate gates. The evidence below
remains the record for immutable directory `9`.

- Network Plugin Manager: `ghcr.io/pasturestack/network-plugin-manager:v0.8.21`
- Network Plugin Manager manifest: `sha256:aab4c05b0801feeca40fa9cb82a52fbfbfe506c609d3df2024fbc07ef4b968e9`
- Network Plugin Manager source: [`PastureStack/network-plugin-manager@2f2418423022264695f90960f4a80b9d20c5826f`](https://github.com/PastureStack/network-plugin-manager/tree/2f2418423022264695f90960f4a80b9d20c5826f)
- Metadata Service: `ghcr.io/pasturestack/metadata-service:v0.9.11`
- Metadata Service source: [`PastureStack/metadata-service@2096eb100a6c900ab70a952483306965c2278fe9`](https://github.com/PastureStack/metadata-service/tree/2096eb100a6c900ab70a952483306965c2278fe9)
- Internal DNS: `ghcr.io/pasturestack/internal-dns:v0.17.11`
- Internal DNS source: [`PastureStack/internal-dns@5459f857cb7ead00888e900d77e4dc713107fef1`](https://github.com/PastureStack/internal-dns/tree/5459f857cb7ead00888e900d77e4dc713107fef1)
- License: Apache-2.0 for each project; Ubuntu, Docker CLI, and bundled packages retain their upstream licenses and notices
- Reviewed: 2026-09-14
- Vulnerability gate: Network Plugin Manager source, binary, and image report 0 detected vulnerabilities and 0 image/source secrets with Trivy 0.74.0; govulncheck, CodeQL, race tests, reproducible build, SBOM, checksums, and provenance attestation passed

Directory `9` is the Network Services `v0.3.7` candidate. It follows Docker's
active native nftables, iptables-nft, or iptables-legacy path without switching
the host, loading legacy modules, or writing both backends. Network Plugin
Manager alone owns host NAT, forwarding marks, and host-port `CATTLE_*` chains;
the IPsec, VXLAN, per-host-subnet, and Flat providers retain only their own
data-plane responsibilities.

On two isolated Ubuntu 26.04 / Docker 29.1.3 hosts, the exact official image
passed bidirectional cross-host workload traffic, published host ports, DNS,
Metadata, platform egress, and component health for all four Linux network
drivers. One host used Docker native nftables; the other passed both
iptables-nft and iptables-legacy with Docker's iptables backend and was restored
to iptables-nft. Docker restart recovery passed. Both hosts were then rebooted
one at a time; after each reboot and after both had rebooted, all four drivers
again passed the complete bidirectional data-path gate. Wrapper content, mode, and
symbolic-link drift were repaired to the selected provider's exact SHA-256 and
regular `0700` file without modifying the link target.

The manager binds each wrapper to one eligible immutable provider ID, prefers
the highest numeric OCI image version, and prevents a nonnumeric development
label from replacing a numeric release. During the short interval before
Metadata publishes a container IP, host-port recovery accepts exactly one IPv4
address in that network's managed subnet and revalidates the same Docker PID;
missing, ambiguous, or raced state preserves the previous working rules.
Official Catalog activation, rollback, and complete test-stack removal remain
gates before this candidate is called production-approved.

## PastureStack IPsec Overlay evidence

The `v0.3.2` candidate in directory `4` adds an explicit host firewall backend
choice and passes it only to `overlay-router`. Its `v0.14.27` image is published;
the immutable manifest digest, source revision, and runtime-image scan are
recorded in `catalog-images.json`. Formal nft-only and explicit-legacy
two-host control-plane lifecycle gates remain pending. An isolated VM
two-container run of the published
`v0.14.27` digest passed XFRM security-association and encrypted-packet checks
and removed its test resources. It is not a formal two-host control-plane
lifecycle. The earlier evidence below belongs to directory `3` and does not
validate or authorize deployment of directory `4`.

- Image: `ghcr.io/pasturestack/ipsec-vxlan-overlay-network:v0.14.26`
- Source: [`PastureStack/ipsec-vxlan-overlay-network@e80db2268c9c0182b3b627e0c185998d9db91524`](https://github.com/PastureStack/ipsec-vxlan-overlay-network/tree/e80db2268c9c0182b3b627e0c185998d9db91524)
- License: Apache-2.0 for the project; Ubuntu, strongSwan, CNI, Weave, and bundled dependencies retain their upstream licenses and notices
- Reviewed: 2026-07-23
- Vulnerability gate: 0 HIGH, 0 CRITICAL, and 0 detected image secrets with Trivy 0.70.0
- Runtime gates: encrypted two-host IPsec traffic, managed CNI, Metadata, DNS, published host ports, daemon restart recovery, rolling replacement, native upgrade, and rollback passed

That version was reviewed as a privileged release candidate. Managed workloads exchanged
bidirectional HTTP and ICMP traffic through AES-GCM XFRM state, resolved service
DNS, reached Metadata, and published the same host port on both isolated hosts.
Complete infrastructure-stack removal and a clean multi-VM acceptance run
remain required before production approval.
