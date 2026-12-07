# ChangeRadar Product Requirements Document

**Status:** MVP requirements baseline (mostly planned; see implementation status below)
**Last updated:** 2026-12-07
**Hackathon submission deadline:** 2026-12-22, 12:00 PM PST / 2026-12-22, 8:00 PM UTC / 2026-12-23, 1:30 AM IST

## Contents

- [Product overview](#product-overview)
- [Users and problem](#target-users-and-problem)
- [Illustrative user journey](#illustrative-user-journey)
- [Functional requirements](#functional-requirements)
- [Non-functional requirements](#non-functional-requirements)
- [MVP acceptance and measures](#mvp-acceptance-criteria)
- [Scope and limitations](#scope-and-limitations)
- [Implementation status](#implementation-status)
- [Related decisions and architecture](#related-decisions-and-architecture)

## Product overview

| Field | Description |
|---|---|
| Product | ChangeRadar |
| Tagline | Know what your code change could affect before it ships. |
| Vision | Help developers understand the potential reach of a Bitbucket pull request before it is merged. |
| Proposed solution | Analyze changed Python files, resolve imports, traverse a dependency graph, and present evidence-backed impacts, risk factors, and likely tests in a Forge-integrated dashboard. |
| Target audience | Developers, pull-request reviewers, engineering leads, and engineering teams using Bitbucket. |
| Unique value | Deterministic static dependency analysis provides traceable impact evidence; an LLM may explain that evidence but cannot invent dependency relationships. |

ChangeRadar is a developer-focused impact-analysis tool for Bitbucket pull requests, not a general AI code reviewer, chatbot, or code-quality checker.

## Target users and problem

**Users:** software developers preparing changes; reviewers assessing pull-request scope; engineering leads coordinating review and test focus; and teams whose source repositories are hosted in Bitbucket.

Developers can see which files changed in a pull request but may not immediately understand which other modules depend on those files, what components could be affected, or which tests deserve attention. ChangeRadar reduces this uncertainty through evidence-backed static dependency analysis. It does not claim that a static dependency proves runtime impact or production failure.

## Illustrative user journey

Consider an illustrative Python e-commerce repository with `auth.py`, `payment.py`, `checkout.py`, and `test_payment.py`. If `payment.py` imports `auth.py` and `checkout.py` imports `payment.py`, a pull request changing `auth.py` may affect `payment.py` directly and `checkout.py` transitively.

The proposed dashboard shows the changed file, the dependency paths (`payment.py → auth.py` and `checkout.py → payment.py → auth.py`), the import evidence supporting those paths, possible related tests such as `test_payment.py`, missing analysis context, and an explainable risk assessment. This is an example of intended behavior, not a measured result.

## Functional requirements

Priority meanings: **MVP** is required for the hackathon MVP; **Should** is desirable if MVP-critical flows are complete; **Later** is deferred. Requirements describe intended behavior, not necessarily implemented behavior.

| ID | Priority | Requirement | Measurable acceptance criteria |
|---|---|---|---|
| FR-001 | MVP | Provide a functional Forge entry point in Bitbucket. | An installed Forge app opens ChangeRadar in the context of a repository pull request; a judge can install it using a production installation link. |
| FR-002 | MVP | Select an accessible workspace repository. | The UI lists only repositories available to the installation/user and records the selected repository identity. |
| FR-003 | MVP | Select a pull request for analysis. | The UI presents pull requests for the selected repository and submits the selected PR identity to the backend. |
| FR-004 | MVP | Retrieve pull-request metadata and changed-file data from Bitbucket. | A real Bitbucket Cloud PR returns metadata and changed-file paths; failures are visible and do not produce a success-shaped empty result. |
| FR-005 | MVP | Classify changed files and retrieve bounded Python source from the relevant commit/base snapshot. | Added, modified, deleted, and renamed paths are represented; source retrieval respects configured limits and reports unavailable files. |
| FR-006 | MVP | Parse Python source and extract absolute and relative imports without executing repository code. | Parser tests cover valid, malformed, absolute, and relative import statements; malformed files yield explicit parse evidence/errors. |
| FR-007 | MVP | Resolve imports to repository files and preserve unresolved imports. | Each extracted import is either resolved to a repository path or represented as unresolved; external imports are not misreported as internal files. |
| FR-008 | MVP | Build a directed dependency graph. | Graph output represents each file as a node and each import relationship as a directed edge with supporting evidence. |
| FR-009 | MVP | Identify direct and transitive dependents and shortest paths from changed files. | Tests verify depth 1 direct impacts, depth 2+ transitive impacts, and shortest paths for a fixture graph. |
| FR-010 | MVP | Handle cycles, deleted files, and renamed files. | Traversal terminates on cyclic fixtures; cycles are surfaced; deleted/renamed paths use the appropriate available base snapshot or report missing context. |
| FR-011 | MVP | Register evidence for relationships and findings. | Every reported dependency/impact has one or more valid evidence IDs pointing to source, reference, and description. |
| FR-012 | MVP | Calculate a reproducible, explainable risk result and expose missing factors. | Identical input yields identical factors, available/missing weights, adjusted score, coverage, label, and evidence references. |
| FR-013 | MVP | Generate a structured AI explanation grounded in deterministic results. | Output validates against a Pydantic response schema; invalid evidence IDs or claims that conflict with deterministic findings are rejected. |
| FR-014 | MVP | Return a deterministic report if AI generation fails or times out. | A test with a failing/timeout fake provider returns a clearly marked deterministic report rather than failing the whole analysis. |
| FR-015 | MVP | Visualize impacts and dependency paths interactively. | A user can select a node/edge and inspect its path and evidence; graph display distinguishes changed, direct, and transitive nodes. |
| FR-016 | Should | Suggest probable affected tests using repository evidence/heuristics. | Suggestions include the basis for the match and are labeled as suggestions, not guaranteed tests. |
| FR-017 | Later | Add optional Jira context from explicitly linked issue keys. | When enabled and authorized, the analysis shows the linked issue reference and source; without access, missing context is reported without blocking core analysis. |
| FR-018 | MVP | Expose analysis status and actionable errors. | Requests expose `pending`, `processing`, `completed`, `partial`, or `failed`; failures include a safe user-facing reason and do not expose secrets or stack traces. |

## Non-functional requirements

| ID | Concern | Requirement |
|---|---|---|
| NFR-001 | Security and privacy | Never execute analyzed source. Authenticate and authorize requests, isolate workspace/installation data, use least privilege, protect secrets, avoid persisting raw source, and treat PR/Jira text as untrusted. |
| NFR-002 | Reliability | Apply explicit external API timeouts, surface partial failures, and use deterministic fallback when optional AI generation is unavailable. No availability or scale guarantee is claimed for the MVP. |
| NFR-003 | Maintainability and modularity | Keep a Python-first modular monolith with separable integration, analysis, risk, and reporting responsibilities; keep JavaScript/TypeScript in frontend and Forge surfaces. |
| NFR-004 | Determinism | Dependency extraction, graph traversal, and risk calculation are deterministic for the same bounded input and configuration. |
| NFR-005 | Explainability | Every reported dependency relationship and risk factor links to evidence or is explicitly identified as unavailable/heuristic. |
| NFR-006 | Input validation | Validate API payloads and AI output with Pydantic; reject invalid states and references rather than silently accepting them. |
| NFR-007 | Bounded work | Set documented, configurable repository/file limits and enforce them before expensive parsing or graph work. Exact limits are TBD pending implementation and evaluation; do not imply unmeasured performance. |
| NFR-008 | Graceful degradation | Unsupported languages, unresolved imports, API failures, parse errors, missing Jira context, and AI failures are visible and do not fabricate results. |
| NFR-009 | Testability | Keep parsers, resolver, graph logic, risk logic, API adapters, and LLM adapter testable independently; use mocks and a fake LLM. |

## MVP acceptance criteria

The MVP is complete only when all of the following are demonstrated:

- A judge can install and access the production Forge application.
- A real Bitbucket pull request can be analyzed.
- Changed Python files are identified.
- Direct and transitive impacts are displayed with relationship paths.
- Every reported dependency has supporting evidence.
- Risk calculations are reproducible and their missing information is visible.
- AI output is schema-validated and constrained to deterministic findings.
- A deterministic report remains available when AI fails.
- The dependency graph is interactive.
- Three labelled evaluation scenarios (low, medium, high impact) have been tested.
- Dependency-extraction and impact-detection precision and recall are measured and reported.
- Limitations, setup, basic testing, and security controls are documented.

## Success metrics

Establish labelled ground truth for three sample scenarios before reporting measured values. All baseline values are **TBD**; no results are claimed yet.

| Metric | Definition | Current result |
|---|---|---|
| Dependency extraction precision | True-positive resolved internal import edges / all predicted internal import edges. | TBD |
| Dependency extraction recall | True-positive resolved internal import edges / all labelled internal import edges. | TBD |
| Impact detection precision | Correctly identified impacted files / all files reported as impacted. | TBD |
| Impact detection recall | Correctly identified impacted files / all labelled impacted files. | TBD |
| Evidence-reference validity | Findings whose evidence IDs resolve to registered evidence / findings with evidence references. | TBD |
| Analysis completion rate | Analyses reaching completed or partial with a usable result / accepted analysis requests. | TBD |
| Analysis latency | Elapsed time from accepted request to result, reported with sample size and distribution. | TBD |
| AI fallback rate | Analyses using deterministic fallback / analyses requesting AI explanation. | TBD |

These are evaluation measures, not promised service-level objectives.

## Scope and limitations

### Out of scope

- Multi-language analysis; runtime impact prediction; autonomous pull-request approval; production failure probability; custom ML training.
- Kubernetes, microservices, Redis/Celery, vector databases, or multi-agent architecture.
- Replacing SonarQube or making enterprise-scale guarantees.
- Confluence, PostgreSQL/Supabase, function/call-site analysis, test-coverage recommendations, historical risk calibration, Rovo, Atlassian MCP, Teamwork Graph, and Marketplace publication as MVP requirements.

### Known static-analysis limitations

Static imports identify possible code dependencies, not proof of runtime execution or actual impact. Dynamic imports, reflection, runtime injection, generated code, plugin loading, and dependency injection may hide relationships. External packages are not resolved as repository files. Unresolved imports and unsupported languages reduce coverage and must remain visible. Suggested tests are heuristic, not guarantees. Deleted/renamed files can only be compared accurately when the relevant base and PR snapshots are available.

## Implementation status

At this document revision, the repository contains an initial FastAPI application, a health endpoint, and first-pass Pydantic schemas/tests. Forge integration, Bitbucket retrieval, analysis pipeline, graph/risk engines, frontend, AI reporting, deployment, and evaluation are **planned, not implemented**. Current `AnalysisStatus` values in code differ from the target status contract in [ARCHITECTURE.md](./ARCHITECTURE.md); align the implementation before exposing analysis status to clients.

## Related decisions and architecture

- Hackathon, scope, and architecture choices: [decision log](./decision-log.md).
- Proposed components, APIs, schemas, security, and validation: [architecture](./ARCHITECTURE.md).
