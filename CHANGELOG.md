# Changelog

All notable changes to this project will be documented here.

This project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Show the Claude plugin developer as "Pramod Begur Nagaraj & DeepAgentLabs Team",
  matching the connector listing, in independent plugin bundle 0.1.11.

## 1.3.4 - 2026-12-12

### Fixed

- Prepare independent plugin 0.1.10 after Claude refused 0.1.9 for commands or web
  addresses in its text. Reword the skills and shared reference guide without
  changing their workflows or safety limits, and drop the author email from the
  Claude manifest. Portal revalidation remains required.

### Added

- Check Claude skill and reference text for restricted words before packaging.

## 1.3.3 - 2026-12-12

### Fixed

- Prepare independent plugin 0.1.9 after Claude refused 0.1.8 with the same
  restricted-file finding. Move the OpenAI-only `plugin.json` and `mcp.json` out of
  the Claude folder and rename its `LICENSE` to `LICENSE.md`. The OpenAI ZIP builder
  restores the portable files. Portal revalidation remains required.

### Added

- Check the Claude plugin folder against a strict file allowlist before packaging.

## 1.3.2 - 2026-12-12

### Fixed

- Prepare independent plugin 0.1.8 after Claude refused 0.1.7: replace the
  928,056-byte icon with an existing compact brand asset, below the unverified
  organization's 500 KiB aggregate image limit. Preserve the large OpenAI icon
  in ZIP assembly and enforce a conservative 500,000-byte source image budget.
  Portal revalidation remains required. The hosted release includes refreshed
  packaging guidance and documentation provenance.

## 1.3.1 - 2026-12-12

### Added

- Prepare Perplexity connector support with a private credential generator, exact
  personal/Enterprise callbacks, supplemental confidential-client registrations,
  protocol/browser checks and setup/proposal guidance. Plugin bundle 0.1.6 keeps
  the existing skills and endpoint; no marketplace publication is claimed.

- Diagnose OAuth consent rejections with safe reason codes in logs and readable
  error descriptions, without logging browser secrets, account keys or tokens.

- Optional public OpenAI plugin domain-verification endpoint, configured by
  `DEEP_AGENTIC_CORE_MCP_OPENAI_APPS_CHALLENGE`. Unconfigured services return 404;
  MCP tool access continues requiring authentication.

### Changed

- Prepare plugin bundle 0.1.5 with ChatGPT-facing initial-release notes in the
  OpenAI publication metadata.

- Set the public Claude and OpenAI plugin display name to DeepAgentLabs -
  AgenticOps in independent plugin bundle 0.1.4.

### Fixed

- Prepare plugin 0.1.7 for Claude directory revalidation by moving OpenAI-only
  agent display metadata outside the submitted folder and restoring it during
  OpenAI ZIP assembly. Move the listing icon to Claude's recommended location.
  Portal policy validation remains required; local validation is not approval.

- Permit the ChatGPT OAuth callback to return submission logins to the OpenAI
  developer portal under the consent form CSP. Verify the full redirect chain
  in Chromium, preventing a blocked first click followed by a consumed-form error.

- Bind each OAuth consent attempt to its own secure browser cookie so opening
  or completing another sign-in tab does not invalidate pending consent.

- Prepare independent plugin bundle 0.1.3 for Claude directory revalidation:
  remove non-image provenance metadata from the logo without changing pixels,
  avoid README image-path code references, and supply Claude listing policy,
  documentation and support links. Python server remains 1.3.0.

## 1.3.0 - 2026-11-26

### Added

- Support optional pre-registered confidential OAuth clients using SHA-256
  client-secret digests and Basic or POST authentication. Require client
  authentication before consuming authorization codes, refreshing connections
  or revoking tokens. Existing public clients continue using PKCE without a
  client secret. Discovery advertises the configured authentication methods.
  A separate directory-client setting merges without overwriting public clients.
- Prepare public plugin 0.1.2 metadata, worldwide availability and no-commerce
  declarations, five positive and three negative draft review cases, a separate
  candidate ZIP builder, demo walkthrough and factual privacy preparation notes.
  No directory submission or publication is performed by these files.

### Changed

- Publish explicit boolean read-only, destructive and open-world tool hints.
  Tools that change stored session state are marked as modifying data; runtime
  actions retain their open-world hint. Authorization checks remain enforced.

## 1.2.1 - 2026-11-26

### Fixed

- Fix browser OAuth consent: preserve the same-origin POST header and allow
  redirects to the registered client's callback origins under Content Security
  Policy. Exact callback validation and browser CSRF checks remain enforced.
- Replace plain consent markup with a responsive, accessible connection page,
  clear permissions and inline API key retry errors. The account creation link
  explicitly says “(open in new tab)” and opens separately from consent.
- Add an isolated Chromium regression check for Allow access, Cancel, cookies,
  callback state and authorization-code exchange to CI.

## 1.2.0 - 2026-11-26

### Added

- Add the `plugins/deepagentlabs` source package with portable and Claude
  manifests, credential-free remote MCP configurations and four shared workflow
  skills for building integrations, diagnosing runs, checking releases and
  investigating fleet incidents. Skills retrieve the existing seven-product
  AI-readable references rather than copying the manuals. Account installation,
  live host evaluation and public submission remain separate work.

- Opt-in ChatGPT OAuth account linking: authorization code with S256 PKCE,
  pre-registered public clients, exact HTTPS callbacks, same-origin browser
  consent using an existing API key, discovery, one-hour access tokens,
  rotating refresh tokens and connection revocation. Automatic renewal uses
  atomic rotation, ancestor replay detection and configurable 30-day inactivity /
  90-day maximum connection lifetimes. Reusing a spent refresh token invalidates
  its entire connection; local API keys and independent connections remain usable.
- Shared, expiring PostgreSQL/Redis OAuth records with hashed secret indexes,
  atomic single-use codes and per-peer endpoint limits. PostgreSQL deployments
  must apply the updated `deploy/supabase/schema.sql` before enabling OAuth.
- OAuth grants retain account identity and recheck the current API-key digest
  and policy on every request and dispatch. Key rotation/revocation invalidates
  linked tokens; existing local API-key authentication remains supported.
- Protocol and storage tests plus a ChatGPT setup and deployment guide. OAuth
  remains disabled until explicitly configured; no live deployment or directory
  submission is included.

### Compatibility and rollout

- Existing API-key clients and local stdio behavior remain supported. OAuth is
  opt-in and requires a hosted rollout, registered public clients and the SQL
  migration; DCR/CIMD and Claude Code loopback callbacks are not implemented.
- Refresh the MCP Server's bundled AI-readable reference for 1.2.0, including
  OAuth lifecycle, shared skill workflows and the new source declarations.
- Plugin 0.1.0 is distributed independently as source and a GitHub Release ZIP.
  Package/registry publication does not deploy the server, install a plugin or
  publish a ChatGPT/Claude directory listing. Live host acceptance remains open.

## 1.1.2 - 2026-11-26

### Documentation

- Refresh the bundled AI references, capability indexes and manifests for all seven products from their current `main` commits: AgenticLens, Agentic Evals, Agentic Chaos, Agentic Sidecar and Control Tower 1.1.0, AI Operations Specification 1.1.0 and MCP Server 1.1.2. The previous bundle carried 1.0.x snapshots.
- Read Sidecar's AI reference from `docs/`, its location since Sidecar 1.1.0, in `scripts/sync_ai_references.py`.
- Point the Sidecar 0.10 migration link at Sidecar's `docs/` folder.

### Compatibility

- No runtime, tool, schema or authorization changes from 1.1.1.

## 1.1.1 - 2026-11-26

### Documentation

- Rewrite the overview as a grouped capability list, matching the AgenticLens documentation layout.
- Add an API reference covering every tool, resource, prompt, HTTP route, entry point and Python integration point, and pin it with the AI-readable documentation in the sidebar.
- Correct stale tool and prompt counts (56 tools, six prompts), name every Lens and Tower tool in the developer guide, and document the seven-product documentation resources for coding agents.
- Bring the limitations page up to date: bundled documentation snapshots, Lens recommendation tools, prompts and resources, and hosted session and key limits.
- Refresh the bundled MCP Server AI reference snapshot.

### Compatibility

- No runtime, tool, schema or authorization changes from 1.1.0.

## 1.1.0 - 2026-11-20

### Added

- Bundle the robust AI references, capability indexes, checksum manifests and license notices for all seven DeepAgentLabs products.
- Add `core.docs_catalog`, `core.docs_search` and `core.docs_read` for offline discovery, bounded reads and search with commit-pinned source citations.
- Expose documentation resources and the `core.build_with_ecosystem` prompt to connected copilots without requiring optional producer packages.
- Verify snapshots from committed product sources and test retrieval through installed-wheel stdio and authenticated HTTP.

### Compatibility

- Existing runtime tools, artifact schemas, draft maturity and hosted authorization boundaries remain unchanged. Documentation snapshot versions are reported separately from installed producers.
- Hosted rollout is an operator deployment; publishing this package does not deploy AWS.

## 1.0.4 - 2026-11-20

### Changed

- Complete product-owned API, CLI, configuration, integration and developer documentation.
- Add a capability index and comprehensive AI-readable source reference with verified source hashes.
- Correct runnable examples and navigation for the existing supported behavior.
- Keep runtime interfaces, artifact schema versions and documented maturity unchanged.

## 1.0.3 - 2026-11-13

### Added

- Add a comprehensive AI-readable reference separate from the human guide.
- Include product-owned API and CLI references, source declarations, applicable schemas, and complete examples.
- Record source selections and checksums for reproducible generation and downstream MCP ingestion.
- Preserve runtime behavior and schema versions; MCP resource integration is a separate task.

## 1.0.2 - 2026-11-13

### Changed

- Provide a short product overview and one complete developer guide with five main sections.
- Limit public navigation to the product guides and remove repetitive implementation and release-note listings.
- Correct reviewed examples and configuration explanations; preserve runtime behavior and schema versions.

## 1.0.1 - 2026-11-12

### Changed

- Add product-focused overviews, developer guides, task-based quickstarts, and downloadable examples.
- Add repository-owned navigation for the shared documentation website.
- Keep runtime behavior and native schema versions unchanged.

## 1.0.0 - 2026-11-05

### Changed

- Mark the coordinated DeepAgentLabs 1.0.0 milestone; ongoing feature and
  validation work remains on the roadmap.
- Preserve existing runtime behavior, native artifact versions and draft/candidate
  schema maturity. This release does not claim independent certification or
  production deployment acceptance.
- Admit sibling 1.x packages where integrations declare bounded dependencies.

### Remaining validation

Independent AIOS review and implementations, security/deployment acceptance,
live-provider validation and the stable contract freeze remain open. The
maintainer authorized this milestone release with those gaps disclosed; none
is recorded as passed. See the shared ecosystem release policy.


## 0.8.0 - 2026-11-04

### Added

- Validate all pinned AIOS 0.4/0.6/0.8 draft families and resolve provenance against explicitly supplied bytes.
- Bundle schemas/catalogs for standalone offline wheel validation and update checksum-pinned image assets to AIOS 0.8.0.
- Export native access observations as privacy-preserving AIOS audit events while retaining actual dispatch/denial/completion meaning.
- Update the candidate ecosystem acceptance baseline; cross-artifact and process rules remain unevaluated unless checked.

Independent review, live/deployment acceptance and the coordinated v1.0 freeze remain open.


## 0.7.0 - 2026-11-04

### Added

- Read-only `core.compatibility` with a packaged candidate acceptance matrix and
  explicit installed-distribution observations. Missing/different packages do
  not become runtime, remote Tower or deployment-health verdicts.
- Installed-wheel stdio protocol acceptance from an empty workspace without
  optional siblings, covering initialization, discovery, tool calls, prompt
  rendering, resource reading and degraded adapter verification.
- Support policy, upgrade/rollback guide, runnable compatibility example and
  hosted diagnostic policy-denial regression coverage.

### Changed

- Align Python 3.10–3.13 and paired-wheel CI with shipped Chaos 0.11.0 and
  Sidecar 0.10.1; retain Lens 0.13.0, Evals 0.12.0, Tower 0.10.0 and pinned AIOS
  assets. Gate generated tool docs, SDK baseline and the offline example in CI.
- Close the local v0.7 integration-readiness milestone and update onboarding,
  session/prompt examples, limitations, sibling and organization-profile docs.
- Native schemas, optional dependency ranges, hosted access restrictions and
  manual AWS deployment remain unchanged. Coordinated v1.0 and independent
  AIOS/security/deployment acceptance remain separate gates.

## 0.6.6 - 2026-11-04

### Changed

- Pin agentic-chaos 0.11.0 and agentic-sidecar 0.10.1 in AWS/Render image recipes
  and update the installed-image regression expectation.
- Document ChaosHub compatibility. No new MCP tool, hosted recipe execution or
  automatic plugin imports; running AWS services are not deployed by this release.


## 0.6.5 - 2026-11-04

- Add read-only `tower.capability_contract` over Tower 0.10's authenticated
  `/contracts/capabilities` route, preserving candidate maturity and schemas.
- Reuse local reader credentials or host-owned per-user bindings and existing
  hosted dispatch authorization; tool arguments cannot select origins or tokens.
- Test real published Tower 0.10.0 discovery and authorization, safe older-server
  404 handling, hosted policy denial and credential isolation.
- Update generated tool docs and examples. No Tower package dependency or sibling
  schema change is introduced. Publishing does not deploy the hosted AWS service.

## 0.6.4 - 2026-11-04

- Pair hosted image recipes and integration CI with Lens 0.13.0 production
  readiness candidate, Evals 0.12.0, Sidecar 0.10.0 and Chaos 0.10.0.
- Align installed-wheel containment acceptance with that same released matrix.
- Document Lens project artifact-service boundaries; existing tools and hosted
  authorization remain unchanged. Publication does not deploy a new service.


## 0.6.3 - 2026-11-04

- Pin standalone image recipes to Sidecar 0.10.0 candidate contract readiness.
- Document native correlation, authority, access-receipt and AIOS boundaries.
- Replace a fixed sleep in the queued revocation regression test with an explicit
  dispatch-queue admission signal, eliminating an authentication timing race.
- Hosted handlers and live runtime bridge are unchanged; publication does not deploy AWS.

## 0.6.2 - 2026-11-04

- Validate against Evals 0.12.0 and document its candidate API, support policy
  and coordinated-major acceptance boundaries. Native report/gate schema 1.0
  and AIOS 0.4-draft exports are unchanged.
- Pin Evals 0.12.0 in hosted image recipes and development checks. Publishing
  this patch does not deploy or modify a running hosted service.

## 0.6.1 - 2026-11-03

### Changed

- Pin Evals 0.11.0 and hosted Lens 0.12.1 for authenticated containment scoring
  and synchronized embedded report schemas/examples.
- Score the Phase 6 real MCP/Sidecar dispatch snapshot with Evals, including
  authenticated bypass, incomplete coverage and unknown-key negative controls.
- Preserve native access records, report/gate schema 1.0 and hosted tool behavior.
  Snapshot coverage remains producer-declared; existing in-flight work is separate.

## 0.6.0 - 2026-11-03

- Bind hosted Tower credentials per authenticated user with dispatch authorization.
- Add independent task-scoped operator stop/revoke bridging to live Sidecar runtimes,
  preserving native acknowledgement, failure and in-flight limits.
- Add the spec-owned exploratory access profile as a producer-attributed extension.
- Add read-only guided onboarding, saved-session resources and source-cited report recall.
- Validate candidate MCP/Chaos wheels with actual Sidecar/Lens adapters, seed-601
  adversarial scenarios and an observed bypassed-enforcement negative control.
- Pair with Chaos 0.10.0 and Sidecar 0.9.2; hosted arbitrary chaos remains disabled.


## 0.5.2 - 2026-11-02

- Add Lens execution-bundle verification with host-owned trust, redacted causal
  links and distinct verification states. See docs/lens-execution-evidence.md.

## 0.5.1 - 2026-10-31

Pairs with Control Tower 0.9.0 automated runbooks. See `docs/tower-0.9-runbooks.md`.

### Added

- Local `tower.runbooks`, `tower.runbook_recommendations`,
  `tower.runbook_executions` and `tower.runbook_execution` reader tools, and
  `tower.runbook_preview`, `tower.runbook_execute`, `tower.runbook_cancel` and
  `tower.runbook_verify` writer tools over Tower 0.9 runbook routes.
  `parameters` accepts at most 20 string-to-string entries; no tool approves or
  revokes.

### Changed

- The `tower.investigation` prompt recommends only eligible runbooks returned by
  `tower.runbook_recommendations` when Tower 0.9 is configured.

### Compatibility

- Hosted MCP still hides and refuses every `tower.*` tool. Runbook tools return
  `Tower HTTP 404` against Tower releases before 0.9.0.

## 0.5.0 - 2026-10-31

Phase 5 (Publishing and Adoption) is complete with hosted access control.
See `docs/access-control.md`.

### Added

- Per-key hosted access policies: `allow` and `deny` tool-name globs, an
  optional `expires_at` and an optional `task_id`. Deny wins. An expired policy
  denies every tool except `core.access_status`. A stored policy that fails
  validation denies every tool. Keys without a policy keep the default hosted
  surface, and policies cannot re-enable `chaos.run_experiment` or `tower.*`.
- Enforcement at dispatch, outside the model: before each hosted handler runs,
  after the caller's session lock is acquired, the server re-authenticates the
  key and reloads its policy. Revocation, policy changes and expiry therefore
  apply to queued calls, retries and existing connections. Calls already
  running are not cancelled. An unreachable key store denies the call.
- Hosted `tools/list` lists only the tools the caller's policy permits.
- Direct hosted calls to `chaos.run_experiment` or `tower.*`, which are hidden
  from hosted `tools/list`, are still refused and now return and log a
  correlated denial record.
- `core.access_status`: the caller's allow/deny lists, task scope, expiry and
  permitted tools. Over local stdio it returns `enforced: false`.
- Correlated MCP-local `mcp.access-decision.v1` evidence. Denied calls return a
  `denial` or `revocation_acknowledged` record in `access_decision`. Every
  hosted call logs JSON `dispatch`/`completion` records (or the denial) to the
  `deep_agentic_core_mcp.access` logger under one `correlation_id`. Records
  never include keys, key digests or tool arguments.
- Policy configuration: `DEEP_AGENTIC_CORE_MCP_API_KEYS` entries may be
  `{"key": ..., "permissions": {...}}`, validated at startup. Supabase/PostgreSQL
  stores policies in a new nullable `mcp.users.permissions` column, and DynamoDB
  in a `permissions` map on the `USER#` item.
- `deep-agentic-core-mcp-admin` operator CLI: `show`, `set-permissions`,
  `clear-permissions` and `revoke` by user ID with the store's credentials, so
  revocation does not depend on the agent's key.
- `examples/hosted_access_status.py`.
- CI runs the PostgreSQL store tests against a `postgres:16` service.

### Changed

- The HTTP endpoint authorizes keys into a principal (user plus policy);
  third-party key stores that only implement `authenticate` keep the default
  surface. Tower's `MCPAccessRevoker` interface is unchanged.

### Upgrade notes

- Supabase/PostgreSQL deployments must re-run `deploy/supabase/schema.sql`
  (or `ALTER TABLE mcp.users ADD COLUMN IF NOT EXISTS permissions jsonb;`)
  before deploying 0.5.0. Without the column, authentication fails with
  HTTP 503. DynamoDB and environment-key deployments need no migration.
- Hosted image pins and sibling dependency ranges are unchanged.

## 0.4.6 - 2026-10-31

### Changed

- Hosted images (`Dockerfile.render`, `Dockerfile.aws`) fetch
  checksum-verified AIOS spec assets from the `v0.6.1` tag instead of
  `v0.5.1`. Only `specification/v0.5/compatibility.json` changes, so the
  hosted server now reports `0.6-draft` as a published but unchecked marker
  and rejects provenance records with the accurate `AIOS-0.5-V03` reason.
  The `0.4-draft` schemas and rule catalog are identical.

## 0.4.5 - 2026-10-31

### Fixed

- `spec.validate_artifact` now fails a Step whose `ended_at` precedes its
  `started_at` under `AIOS-0.4-P04`, as the Run-level check already did.
- An artifact type the declared marker does not publish (for example a
  provenance record labeled `0.4-draft`) is rejected with an
  `AIOS-0.5-V03` compatibility decision instead of an accept decision
  beside the error.

### Added

- `tests/test_spec_conformance_suite.py` runs the AIOS v0.6.1 portable
  conformance suite from the sibling checkout: `0.4-draft` cases must match
  the expected outcome and rule citations, and `0.6-draft` provenance cases
  must be rejected under `AIOS-0.5-V03`. See `docs/aios-0.6.1.md`.

## 0.4.4 - 2026-10-31

### Added

- Agentic Chaos 0.9.0 (roadmap v0.9 Resilience Probes & Resilience Score)
  compatibility: `chaos.export_aios_run` passes a scored report's derived
  `resilience_score` measurement and its probe/score producer extension
  through unchanged (`tests/test_chaos_aios_export.py`). Probes, scoring and
  run history stay Python/CLI capabilities; no new MCP tool, and hosted HTTP
  still rejects `chaos.run_experiment`. See `docs/chaos-0.9.md`.

### Changed

- Hosted images pin `agentic-chaos==0.9.0` and `agentic-sidecar==0.9.1`;
  `tests/test_hosted_image.py` requires Chaos 0.9.0 or later.

## 0.4.3 - 2026-10-31

### Added

- AgenticLens 0.11.0 (roadmap v0.9 Optimization Intelligence) compatibility:
  read-only `lens.optimization_analyze` ranks evidence-backed optimizations from
  supplied `Run` traces (prompt caching and compression, retrieval pruning and
  reranking, memory summarization, tool caching, retry policy, redundant steps,
  unnecessary handoffs, quality-cost trade-offs) with projected benefit,
  confidence and quality risks kept separate. It never writes a decision ledger
  or changes anything. Older Lens installs degrade only this tool with an
  explicit `agenticlens>=0.11.0` unavailable error.

### Changed

- Hosted images pin `agenticlens==0.11.0`; `tests/test_hosted_image.py` requires
  at least 0.11.0.

## 0.4.2 - 2026-10-31

### Added

- Agentic Evals 0.10.0 compatibility: hosted images and the development
  dependency pin `agentic-evals==0.10.0`. `spec.validate_artifact` reports Runs
  carrying Evals AIOS evaluation evidence as aligned, and
  `tests/test_evals_aios_evidence.py` checks this, including an orphaned
  evaluation cited as `AIOS-0.4-P08`. The bundled native Evals schemas are
  unchanged (Evals 0.10.0 ships the same documents). See
  `docs/evals-0.10-aios-evidence.md`.
- PostgreSQL (Supabase) storage for hosted API keys, per-user sessions and
  signup limits, selected by `DEEP_AGENTIC_CORE_MCP_DATABASE_URL`. The Render
  Blueprint now uses it instead of Render Key Value; `deploy/supabase/schema.sql`
  creates the private schema and least-privilege service role. Its connection
  pool is sized from the request concurrency limit and closed on shutdown or
  failed startup.

### Changed

- Key rotation/revocation conflicts raise `KeyConflictError` for every backend.
- Fix transport and signup test fixtures that leaked remote mode into later tests.

- Roadmap only, decided after the 0.4.0 release: Phase 4 (Unified Workflows) is
  now complete as of 0.4.0, which its release notes below still call the first
  slice. The access-containment items (tool-level permissions, revocation at
  dispatch, stop/revoke, denial evidence, hosted Tower credentials) move to
  Phase 5.

## 0.4.1 - 2026-10-19

- Discover installed Sidecar 0.9 task-authority, revocation and redacted-evidence
  APIs without constructing a task or exposing runtime controls.
- Pin Sidecar 0.9.0 in standalone hosted image recipes; native evidence remains
  compatible and no new remote authority API is claimed.
- Remove automatic AWS deployment from the release pipeline. Package/GitHub/MCP
  Registry publication remains; existing deployment scripts are manual operator tools.
- Document Sidecar authority, privacy, evidence and ownership boundaries.

## 0.4.0 - 2026-10-19

First Phase 4 (Unified Workflows) slice. No sibling release, dependency range
or hosted image pin changes.

### Added

- `core.compare_runs`, `core.release_check`, `core.incident_summary` and
  `core.export_report`, the `resource://workflows/release-check` resource and a
  `core.release_check` prompt (contributed in #40).
- `core.release_check` fails closed. Evaluation reports go through the Evals
  release gate, the same path as `lens.slo_summary`, so every `GateConfig`
  threshold applies (strict by default) and unknown threshold keys are rejected.
  Comparisons are validated with the Lens comparison model and chaos evidence
  must be a `chaos.run_experiment` report. `required_evidence` (default: all
  three kinds) makes absent evidence a blocking `missing` gate. Each gate reports
  `passed`, `failed`, `invalid` or `missing` with reasons and observed values.
- `core.incident_summary` reports regressions, chaos crashes or timeouts, failed
  evaluation cases and blocked release gates, and `no_signals` when nothing failed.
- `core.export_report` returns an MCP-local `mcp.unified-report.v1` envelope
  naming its generator; it is not an AIOS artifact.
- `docs/unified-workflows.md` and `examples/unified_release_check.py`.

### Changed

- `core.compare_runs` and `lens.compare_runs` share one code path, and
  `lens.compare_runs` now returns invalid runs as a structured error.
- Correct the Sidecar 0.8.5 discovery status in `docs/integrations.md` and add
  the Agentic Evals integration.

## 0.3.14 - 2026-10-19

Pairs with Agentic Evals 0.9.0 (roadmap v0.9 judge reliability, cost and
live-target resilience).

### Changed

- Re-sync the bundled native Evals report and gate schemas from
  `agentic-evals==0.9.0`, so `evals.validate_artifact` and the Lens report tools
  enforce the new optional judge summary, live-target summary and per-case
  `target_status` fields. Reports from Evals 0.7.2 to 0.8.0 still validate.
- Pin the published AWS/Render images to `agentic-evals==0.9.0` alongside
  Lens 0.10.0 and Chaos 0.8.0. No MCP tool is added or changed.
- Document Evals 0.9.0 validation: structural only, with no gate
  recomputation, and an unavailable judgment never treated as a pass.

## 0.3.13 - 2026-10-18

Pairs with Agentic Chaos 0.8.0 (roadmap v0.8 workflows, declarative
experiments and explosion radius).

### Changed

- Pin the published AWS/Render images to Chaos 0.8.0. Existing MCP tool
  boundaries are unchanged.
- `chaos.export_aios_run` passes through the workflow summary that Chaos 0.8
  adds to merged workflow reports. No new MCP tool is added.
- Document Chaos 0.8 workflow evidence and its limits. Hosted HTTP still
  rejects `chaos.run_experiment`.

## 0.3.12 - 2026-10-18

Pairs with AgenticLens 0.10.0 (roadmap v0.8 advisory runtime routing).

### Added

- Read-only `lens.routing_decide`: selection explanations, fallback chains,
  constraint rejections, confidence, policy/report hashes from saved ModelFit
  evidence. Never executes model callbacks or writes a routing audit file.
- Graceful per-tool unavailability with older Lens and routing boundary tests.

### Fixed

- Workspace checkout imports now precede stale sibling virtualenv installations.

### Changed

- Hosted AWS/Render images pin `agenticlens==0.10.0`; Chaos stays at 0.7.0.

## 0.3.11 - 2026-10-18

Pairs with `agenticlens` 0.9.0 (v0.7 ModelFit).

### Added

- `lens.modelfit_recommend`: recommend a model per task category from one or
  more supplied experiment reports, with an optional ModelFit `config` and
  per-variant `variant_metadata` (provider, deployment, capabilities). Returns
  a compact recommendation per category (status, model, confidence, fallback,
  per-case savings, high-severity risks), `unfit_category_ids`, and the full
  ModelFit report with its task-level model matrix. Each source's `sha256` is
  the digest of the report's canonical JSON.
- The tool is read-only: it calls no model and stores nothing. It needs
  `agenticlens>=0.9.0` and reports "unavailable" on older installs without
  affecting other tools.

### Changed

- Hosted AWS and Render images pin `agenticlens==0.9.0` (was 0.8.0).

## 0.3.10 - 2026-10-17

### Changed

- Pin published AWS/Render images to Chaos 0.7.0; preserve existing MCP tool boundaries.
- Document advanced Chaos evidence compatibility and synthetic containment limits.

## 0.3.9 - 2026-10-17

Pairs with `agenticlens` 0.8.0 (v0.6 test-suite and dataset management).

### Added

- `lens.suite_from_traces`: convert trace runs into a draft agentic-evals
  suite. Successful runs become `needs_review` cases expecting their tool
  trajectory and latency/cost within a margin; PII is masked by default
  (`redact`, or `hash` with a random per-call salt unless `salt` is given);
  failed runs are returned in `skipped` with a reason.
- `lens.suite_check`: suite summary, exact/near/conflicting duplicates, and
  the approval checks AgenticLens runs (review, unmasked PII by type and
  location only, conflicting duplicates), with `approvable` and a value-free
  `pii` scan listing each unmasked value's case, field and type.
- Both tools are read-only and store nothing. They need `agenticlens>=0.8.0`
  and report "unavailable" on older installs without affecting other tools.

### Changed

- Hosted AWS and Render images pin `agenticlens==0.8.0` (was 0.7.0).

## 0.3.8 - 2026-10-17

### Added

- Offline validation against the exact published Evals 0.7.2 report and gate
  schemas, with pinned upstream parity tests and packaged schema resources.
- Native JSON boundary tests for nested invalid scores, failed gates, unknown
  additive fields, unsupported versions and value-free diagnostics.

### Changed

- Report consumers reject malformed/partial native artifacts before projecting
  or analyzing them. Send full JSON reports rather than summary-only objects.
- New read-only `evals.validate_artifact` works over stdio and authenticated HTTP.
- Lens report analysis/audit/SLO tools validate input; produced SLO gates validate too.

## 0.3.7 - 2026-10-17

Pairs with `agentic-chaos` 0.6.0 (pytest plugin and chaos contracts).

### Changed

- Hosted AWS and Render images pin `agentic-chaos==0.6.0` (was 0.5.3).
  `chaos.export_aios_run` output now carries `calls: {recorded, dropped}` and,
  when a target crashed, `unhandled_error` in the `io.deepagentlabs.agentic-chaos`
  extension. The run, steps and evidence are unchanged.
- No MCP tool, schema or transport change. Chaos contracts and the pytest
  plugin are not exposed as MCP tools; HTTP still rejects `chaos.run_experiment`.
  `agentic-chaos>=0.5.1` remains the floor for AIOS export.

## 0.3.6 - 2026-10-17

### Added

- Twelve local `tower.*` tools over the authenticated Control Tower 0.6.0 HTTP
  API, covering inventory, evidence, investigation and approved staging recovery.
- Separate configured reader/writer authority, fixed origin, encoded target IDs,
  refused redirects, bounded requests/responses and secret-safe failures.
- `tower.investigation` prompt with citations, explicit uncertainty, untrusted
  evidence boundaries and separate human approval through Tower HTTP/CLI.
- Hosted Tower calls are rejected until per-user credential binding exists.
  Tower remains optional and other MCP tools work without it.


## 0.3.5 - 2026-10-13

Pairs with `agenticlens` 0.7.0 (v0.5 advanced evaluation and diagnosis) and
`agentic-chaos` 0.5.3.

### Added

- `lens.diagnose_run`: AgenticLens diagnosis of a trace run (failure taxonomy,
  faulty step and agent, incident timeline, anomalies against optional
  baseline runs, guardrail status, investigation narrative). Accepts
  `config` (rule thresholds and budgets) and `budget` (analysis caps).
- `lens.score_analysis`: deterministic vs model-based scores, judge cost kept
  separate from agent cost, and evaluator disagreement for an evaluation
  report.
- Both tools are read-only and need `agenticlens>=0.7.0`; with an older
  install they report the missing capability and other Lens tools keep
  working.

### Changed

- The AWS and Render images pin `agenticlens==0.7.0` and
  `agentic-chaos==0.5.3`; the hosted-image test requires Lens 0.7.0.

## 0.3.4 - 2026-10-13

Brings the hosted service up to the Phase 3 feature set. 0.3.3 shipped the
server code, but the hosted images still used the earlier sibling versions.

### Fixed

- The AWS and Render images pin `agenticlens==0.6.1`, so every hosted
  `lens.analyze_workflow` finding resolves its step provenance (model-swap and
  chaos-impact findings were unresolved with 0.5.0).
- The AWS and Render images install `agentic-chaos==0.5.1`, so the hosted
  `chaos.export_aios_run` and `chaos.list_faults` work. HTTP still rejects
  `chaos.run_experiment`; no target script runs on the hosted service.
- `scripts/fetch_schema_assets.py` fetches the `ai-operations-spec` v0.5.1
  assets into a spec-root layout: the three v0.4 schemas plus
  `conformance-rules.json` and `compatibility.json`, each checksum-verified at a
  pinned commit. Hosted `spec.validate_artifact` now returns the full
  rule-by-rule conformance report, and the catalog resources are listed.
- The workspace image and build helper copy `agentic-chaos` and the spec
  catalogs from sibling checkouts.

### Added

- `tests/test_hosted_image.py` fails if the hosted images fall behind the
  sibling versions or spec assets the adapters need.

### Changed

- Release package, MCP Registry metadata, and runtime version as `0.3.4`.

## 0.3.3 - 2026-10-13

Completes Phase 3 (3a AgenticLens, 3b Agentic Chaos, 3c AI Operations
Specification). Pairs with sibling patch releases `agenticlens` 0.6.1,
`agentic-chaos` 0.5.1 and `ai-operations-spec` 0.5.1. Every sibling stays an
optional dependency and degrades instead of failing boot.

### Added

- **Finding provenance (3a).** Each `lens.analyze_workflow` recommendation now
  has a `provenance` block:
  - the artifact: `workflow_id` when the artifact carries one, plus a
    `sha256` digest of its canonical JSON
  - the workflow step: `id`, `id_in_artifact`, `name`, `type`, `index`
  - evidence span IDs and sources, and the producer
  - `resolved`, true only when the step and every span exist under IDs the
    artifact itself carries (IDs AgenticLens generates do not count)

  `provenance_summary` counts resolved findings and lists unresolved ones by
  title.
- **AIOS run export (3b).** `chaos.run_experiment` attaches `aios_run`, an AI
  Operations v0.4-draft Run built by `agentic-chaos`'s own exporter
  (`>=0.5.1`), with `aios_export` reporting its validation (`aligned`,
  rule-cited `issues`, `claim`). New arguments: `export_aios` (default true)
  and `workflow_id`. With an older `agentic-chaos`, the result reports
  `aios_export.available=false`.
- **`chaos.export_aios_run` tool.** Converts a saved report, or the session's
  last experiment, into a validated AIOS run without running code, so it is
  also listed over HTTP.
- **Script allow/deny policy (3b)** for `chaos.run_experiment`:
  - `DEEP_AGENTIC_CORE_MCP_ALLOWED_SCRIPT_GLOBS` (opt-in allowlist) and
    `DEEP_AGENTIC_CORE_MCP_DENIED_SCRIPT_GLOBS`, matched against the
    workspace-relative path
  - deny wins, and `.venv`, `site-packages` and `.git` are always denied, at the
    workspace root or nested
  - `core.health` reports the active policy as `chaos_script_policy`
- **Version routing (3c).** `spec.validate_artifact` validates against the
  schema set the artifact's `spec_version` names, loaded from the spec's
  `specification/v0.5/compatibility.json`. Unpublished, malformed or missing
  markers are rejected rather than re-validated against another version.
  `compatibility` reports the decision and the v0.5 rule (`AIOS-0.5-V01`–`V06`).
  Only markers this server implements rules for (`0.4-draft`) are loaded. Any
  other set the spec publishes appears as `published_unchecked_versions`, and its
  artifacts are rejected rather than checked with the wrong rules.
- **Rule-cited conformance (3c).** `spec.validate_artifact` returns a
  `conformance` report:
  - every rule from `specification/v0.4/conformance-rules.json`, with
    `pass` / `fail` / `not_evaluated` / `not_applicable` status
  - each issue labeled with its rule ID (`AIOS-0.4-P01`–`P12`, `X01`, `U02`,
    `E01`)

  Server presentation fields are separated and labeled in `server.note`.
- New semantic checks: P12 (retry attempts keep distinct identities and link to
  the prior attempt) and X01 (Workflow references must be `external`).
- Resources `resource://specs/aiops/v0.4/conformance-rules` and
  `resource://specs/aiops/v0.5/compatibility`. Schema resources are now
  generated for every loaded schema set.
- `core.verify`/`core.health` report `supported_versions` and catalog
  availability for the spec adapter, and `aios_export` for the chaos adapter.
- `examples/phase3_walkthrough.py` and `examples/provenance_workflow.json`.

### Changed

- `spec.validate_artifact` skips semantic checks when schema validation fails
  (`semantic_checked: false`), so they no longer crash on missing fields the
  schema already reported. Semantic rules then show `not_evaluated`.
- The draft-alignment claim cites the 2026-10-13 observation date.
- Release package, MCP Registry metadata, and runtime version as `0.3.3`.

## 0.3.2 - 2026-10-12

### Added

- Verify Agentic Chaos v0.5 fault catalog discovery and streaming experiment
  events through the existing MCP tools with real sibling integration tests.
- Offline `examples/chaos_stream_target.py` and usage documentation for local
  stdio streaming experiments. New faults are discovered dynamically from the
  optional installed Chaos package; hosted HTTP continues to reject execution.

### Changed

- Release package, MCP Registry metadata, and runtime version as `0.3.2`.
- Pin a dedicated CI job to Chaos `v0.5.0` alongside latest-sibling coverage;
  document source-checkout and explicit workspace setup for wheel installations.
- Document Chaos v0.5 compatibility without adding a hard sibling dependency or
  claiming new MCP profile/provider configuration APIs.

## 0.3.1 - 2026-10-12

### Fixed

- Exercise all v0.7 discovery capabilities and module inventory with a fake
  package/tree in credential-free CI; link to the published Sidecar v0.7.0 guide.

- Sidecar discovery detects installed decision and v0.7 operations APIs instead
  of hardcoding scaffold/runtime-not-ready status. Explicit connection/control
  flags prevent installed capabilities from being mistaken for a live MCP task.
- Module inventory reports installed modules separately from missing planned
  modules; regenerated tool descriptions retain placeholder support boundaries.

## 0.3.0 - 2026-10-04

### Added

- GitHub Actions AWS deployment after successful version-tag PyPI publication, with scoped
  deployment credentials, immutable images, change-set safeguards, and MCP smoke checks.
- Optional CloudFront custom-domain HTTPS configuration and explicit browser
  origin compatibility during domain migration.
- AWS signup portal with generated user identities, DynamoDB-backed hashed API
  keys, immediate rotation/revocation, shared signup limits, and existing-key migration.
- Authenticated multi-user Streamable HTTP transport, per-user Redis workflow
  state, bounded storage with expiry, request/concurrency limits, and Host/Origin
  validation. Stateless transport supports multiple workers without affinity.
- HTTP installation extra, deployment guide, analysis/validation container, and
  filtered container build helper. HTTP never exposes chaos script execution.
- Tool dispatch runs synchronous work off the event loop. AgenticLens evaluation
  integration now uses its public API re-exports.
- `sidecar.status` and `sidecar.module_inventory` tools, wiring `agentic-sidecar`
  into the MCP server through a degrading adapter (Phase 3d). These report
  connectivity and scaffold/module inventory only, since the `agentic-sidecar`
  decision runtime is not implemented upstream yet.

### Fixed

- MCP initialization now reports the package version instead of an empty string.

## 0.2.0 - 2026-08-08

### Added

- `core.verify` tool checking agenticlens, agentic-chaos, and ai-operations-spec connectivity.
- `core.session_state` tool exposing the in-memory session's stored artifacts and call history.
- In-memory session store (`services/session.py`) so `lens.analyze_workflow` -> `lens.report_summary`
  -> `lens.compare_runs` -> `chaos.run_experiment` can share artifacts without the client resending
  them; tools accept an optional `session_id` argument.
- `lens.report_summary` tool rendering a Markdown workflow report via AgenticLens's `MarkdownExporter`.
- `lens.compare_runs` tool wrapping AgenticLens's baseline/candidate trace comparison and regression
  detection.
- `lens.slo_summary` tool applying release-gate style SLO thresholds to an evaluation report.
- `lens.audit_report` tool returning case-by-case evaluation detail, optionally with an HTML report.
- `chaos.run_experiment` tool running a workspace-sandboxed target script inside a chaos session and
  reporting the resulting fault events (mirrors the agentic-chaos CLI's `chaos run`).
- `examples/chaos_target.py`, a minimal `chaos_call()`-instrumented script for `chaos.run_experiment`.
- Real `prompts/list` and `prompts/get` handlers, with prompt arguments and rendered templates
  (previously the prompt registry existed but was never wired into the server).
- Tool metadata (`category`, `prerequisites`, `expected_duration`, `mutates_session`) on every tool,
  surfaced to MCP hosts via `Tool.annotations`/`Tool._meta`.
- `core.health` now returns adapter availability/version, loaded tool/resource/prompt counts, the
  resolved workspace root, and recent successful-call timestamps, instead of just `{"status": "ok"}`.
- `docs/tools.md`, a generated tool reference (name, description, category, prerequisites, expected
  duration, mutation/side-effect flags, and full input schema per tool) produced by
  `scripts/generate_tools_doc.py` from `tools/registry.py`, so it can't drift out of sync with what
  `tools/list` actually returns. `make docs` regenerates it; `make docs-check` fails if it's stale.

### Changed

- Adapters (`adapters/agenticlens.py`, `adapters/agentic_chaos.py`, `adapters/ai_operations_spec.py`)
  now import their sibling repo defensively: a missing/broken sibling no longer crashes server boot,
  it surfaces as `"available": false` through `core.verify`/`core.health` and a structured tool error.

### Fixed

- `chaos.run_experiment`'s `timeout_seconds` now actually bounds wall-clock time. It previously ran
  the worker thread inside a `with ThreadPoolExecutor(...)` block, whose `__exit__` calls
  `shutdown(wait=True)` and blocked for the thread to finish regardless of the timeout having already
  fired.
- `server.py` no longer indexes `SCHEMA_DOCUMENTS` directly when building the schemas resources
  (`SCHEMA_DOCUMENTS["workflow.schema.json"]`, etc.); a missing/broken `ai-operations-spec` sibling
  used to raise `KeyError` at import time, crashing server boot before `core.verify` could report it
  as unavailable. `ai_operations_spec.py` now exposes `schema_resource_content()`/
  `list_schema_resources()` that both derive from what actually loaded, so `resources/list` and
  `resources/read` degrade consistently with everything else.
- `examples/sample_workflow.json` previously failed `Workflow` validation outright (missing
  `start_time`) and was too thin to exercise the recommendation engine even if fixed. It's now a
  valid, richer workflow (6 steps, real metrics) that produces real `lens.analyze_workflow`/
  `lens.report_summary` recommendations (excessive retrieved chunks, a duplicate tool call, long
  conversation history) instead of an empty or erroring result.
- `handle_call_tool` now catches any exception a tool handler raises (e.g. a pydantic
  `ValidationError` from malformed workflow/run input) and returns a structured
  `{"ok": false, "error": ...}` payload instead of letting it propagate past the MCP dispatch boundary.

## 0.1.3 - 2026-08-07

### Added

- `lens.analyze_workflow` tool backed by AgenticLens recommendation engine.
- `chaos.list_faults` tool exposing the agentic-chaos fault registry.
- `spec.validate_artifact` tool for structural and semantic validation against AI Operations v0.4 draft.
- MCP resource endpoints for AI Operations v0.4 schemas (workflow, run, common).
- `resources/read` handler returning resource contents.
- Adapter layer for sibling repos (agenticlens, agentic-chaos, ai-operations-spec).

### Changed

- Tool dispatch now passes arguments through to handlers.
- `inputSchema` on advertised tools reflects actual argument schemas.
- Switched from `AnyUrl` to plain string for resource URIs.
- Server handlers registered via `add_request_handler` instead of decorators.

## 0.1.2 - 2026-07-28

### Added

- Initial MCP server with `core.health` and `core.version` tools.
- Tool registry, resource catalog, and prompt catalog scaffolding.
- stdio transport via `mcp` SDK.
- CI workflow and PyPI Trusted Publishing.
