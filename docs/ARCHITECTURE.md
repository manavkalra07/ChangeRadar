# ChangeRadar Architecture

**Status:** Proposed MVP architecture; only the initial FastAPI scaffold and first-pass schemas are implemented.
**Last updated:** 2026-12-07
**Hackathon submission deadline:** 2026-12-22, 12:00 PM PST / 2026-12-22, 8:00 PM UTC / 2026-12-23, 1:30 AM IST

## Contents

- [Architecture style and implementation status](#architecture-style-and-implementation-status)
- [Technology stack](#technology-stack)
- [System context](#system-context)
- [Forge integration](#forge-integration-design)
- [Repository structure](#repository-structure)
- [Analysis pipeline](#analysis-pipeline)
- [Graph and impact model](#graph-and-impact-model)
- [Risk scoring](#risk-scoring-design)
- [API and data contracts](#api-and-data-contracts)
- [AI safety](#ai-safety-and-validation)
- [Security](#security-design)
- [Testing and limitations](#testing-strategy-and-architecture-limitations)
- [Open decisions](#unresolved-technical-decisions)

## Architecture style and implementation status

Use a Python-first **modular monolith** for the analysis API and a React/TypeScript UI hosted as Forge Custom UI. Python owns source parsing, import resolution, graph construction, risk, and report validation. JavaScript/TypeScript is limited to the React frontend and required Forge components.

**Implemented:** a FastAPI application, `/health`, initial configuration, and first-pass Pydantic schemas/tests. **Planned:** Forge app, Bitbucket integration, analysis services, graph/risk engine, LLM adapter, dashboard, deployment, and persistence. The current backend is not yet a complete product or deployable judge experience. See [PRD implementation status](./PRD.md#implementation-status) and [decision log](./decision-log.md).

## Technology stack

| Area | Proposed choice | Status / note |
|---|---|---|
| Backend | Python, FastAPI, Pydantic, Pydantic Settings, HTTPX, Pytest | FastAPI, Pydantic, Settings, HTTPX, and Pytest are in the initial backend setup; integration and analysis behavior is not implemented. |
| Static analysis | Python `ast`, `pathlib` | Planned; parse source without executing it. |
| Graph | NetworkX | Planned; dependency not yet added. |
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, React Flow | Proposed; no frontend implementation yet. |
| Atlassian | Forge Custom UI and Bitbucket Cloud REST API | Mandatory target; Forge app and API integration are not implemented. |
| Optional Atlassian | Jira Cloud REST API (Tier 2); Confluence API (Tier 3) | Deferred; not required for MVP. |
| AI | Provider-independent LLM adapter; OpenAI or Gemini candidates; Pydantic-validated output; FakeLLM tests | Provider and data-sharing policy unresolved; AI is explanation-only. |
| Persistence | In-memory results for MVP; SQLite/SQLAlchemy/Alembic Tier 2; PostgreSQL/Supabase Tier 3 | Proposed; in-memory loses results on process restart. |
| Deployment | Forge for Atlassian app; Render or Railway candidates for FastAPI; Vercel only if separate frontend hosting is needed | Providers are proposed, not selected. Exact Forge Remote deployment must be tested. |
| Configuration | Environment variables and appropriate secure secret storage | No credentials in frontend or source control. |

## System context

Solid nodes are mandatory MVP components; dashed nodes are optional/deferred. Diagram represents the target design, not current implementation.

```mermaid
flowchart LR
    Dev[Developer / reviewer]
    BB[Bitbucket Cloud]
    subgraph Forge[Forge application - mandatory]
        UI[React Custom UI dashboard]
        Entry[Bitbucket PR action]
    end
    API[FastAPI backend]
    BBI[Bitbucket integration service]
    AST[Python AST parser]
    Resolver[Import resolver]
    Graph[NetworkX dependency graph]
    Impact[Impact engine]
    Evidence[Evidence registry]
    Risk[Risk scoring engine]
    AI[AI report generator]
    Validator[Response validator]
    Fallback[Deterministic fallback]
    Store[(In-memory analysis result storage)]
    Jira[Jira context - Tier 2]
    Confluence[Confluence - Tier 3]

    Dev --> Entry
    Entry --> UI
    UI -->|Forge Remote request| API
    API --> BBI
    BBI -->|PR metadata, changed files, bounded source| BB
    BBI --> AST --> Resolver --> Graph --> Impact
    Impact --> Evidence
    Evidence --> Risk
    Impact --> AI
    Risk --> AI
    Evidence --> AI
    AI --> Validator
    Validator -->|valid explanation| Store
    Validator -->|unavailable or invalid| Fallback --> Store
    Risk --> Store
    Evidence -. optional explicit issue links .-> Jira
    Jira -. optional context .-> API
    Confluence -. deferred context .-> API
    Store --> API
    API --> UI
    classDef optional stroke-dasharray: 5 5
    class Jira,Confluence optional
```

### Component responsibilities

- **Forge entry/UI:** launch analysis in Bitbucket and render status, summary, graph, evidence, and missing-data notices.
- **FastAPI/API layer:** validate requests, authorize installation/workspace context, orchestrate analysis, and validate responses.
- **Bitbucket adapter:** retrieve PR metadata, changed files, and bounded source snapshots using documented APIs and permitted credentials.
- **Analysis modules:** parse, resolve, build graph, traverse impacts, detect cycles, and register evidence.
- **Risk engine:** compute deterministic factor scores, availability/weights, coverage, and risk label.
- **Report generator:** request a schema-constrained explanation using only deterministic results and evidence identifiers.
- **Fallback/storage:** build a deterministic summary on LLM failure; keep results in process memory for MVP only.
- **Optional adapters:** Jira issue lookup is Tier 2; Confluence is Tier 3. Neither may block core analysis.

## Forge integration design

### Proposed entry point

Use a Forge Custom UI Bitbucket entry point. The official [Bitbucket module index](https://developer.atlassian.com/platform/forge/manifest-reference/modules/index-bitbucket/) describes:

| Module | Documented placement | MVP assessment |
|---|---|---|
| `bitbucket:repoPullRequestAction` | Item in pull-request more-actions menu; opens a modal. | **Recommended spike starting point:** explicit user action in PR context; potentially constrained space for graph. |
| Repository pull request card | Card in right sidebar of pull-request page. | Good persistent summary surface; test available space and interaction limits. |
| Repository main menu page | Item in repository left navigation, opens a new page. | More room for full dashboard but less directly tied to one PR. |

Exact manifest properties, module context, authentication behavior, and feasible graph interaction are pending official documentation verification and a Forge installation spike. Recommendation is to begin with the PR action, then switch to the card or main-menu page only if the graph experience requires it.

### Forge Remote and trust boundary

The proposed Forge-to-FastAPI connection uses Forge Remote. The backend must validate Forge Invocation Tokens (FIT/JWT) using the official verification guidance and a trusted configured app ID; token validation alone does not replace authorization. The service must additionally authorize the caller against the installation, workspace, repository, and requested PR, and isolate tenant data.

- Use minimum necessary **read-only** product permissions; determine exact scopes and endpoints from current Bitbucket documentation during implementation. Do not guess or hard-code unverified scopes/endpoints here.
- Declare only the required external services/egress in Forge configuration and FastAPI deployment policy.
- Keep credentials server-side in secure storage/environment configuration; never put Bitbucket tokens, LLM keys, or FIT-verification secrets in frontend bundles.
- Provide a production deployment and an installation link accessible to judges; test with a separate eligible workspace.
- Minimize source transfer and retention. In-memory MVP storage does not imply source is safe to send to an LLM; source code and secrets are excluded from LLM prompts.

References: [Forge Remote essentials](https://developer.atlassian.com/platform/forge/remote/essentials/), [Forge remotes manifest reference](https://developer.atlassian.com/platform/forge/manifest-reference/remotes/), and [Forge app distribution](https://developer.atlassian.com/platform/forge/distribute-your-apps/).

## Repository structure

### Existing repository folders

Inspected on 2026-12-07:

```text
ChangeRadar/
├── atlassian/                 # currently placeholder (.gitkeep)
├── backend/
│   ├── app/                   # FastAPI skeleton and first-pass schemas
│   ├── tests/                 # initial API/schema tests
│   └── requirements.txt
├── docs/
│   ├── ARCHITECTURE.md        # this target design
│   ├── PRD.md
│   └── decision-log.md
├── frontend/                  # currently placeholder (.gitkeep)
├── .gitignore
└── README.md
```

### Proposed target structure

This is a plan only. Do not create the folders until implementation tasks require them.

```text
ChangeRadar/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── core/
│   │   ├── schemas/
│   │   ├── integrations/
│   │   ├── services/
│   │   ├── analysis/
│   │   │   ├── parser.py
│   │   │   ├── resolver.py
│   │   │   ├── graph.py
│   │   │   ├── impact.py
│   │   │   ├── evidence.py
│   │   │   └── risk.py
│   │   └── intelligence/
│   └── tests/
├── frontend/
├── atlassian-app/
├── sample-repositories/
├── docs/
├── learning-lab/
├── .env.example
├── .gitignore
└── README.md
```

## Analysis pipeline

The analysis core is deterministic and independent of the UI; optional context/AI stages cannot create dependency facts.

```mermaid
sequenceDiagram
    actor User as Developer
    participant UI as Forge React UI
    participant API as FastAPI
    participant BB as Bitbucket adapter/API
    participant Parser as AST parser
    participant Graph as Resolver/graph/impact
    participant Evidence as Evidence + risk
    participant Jira as Optional Jira adapter
    participant LLM as Optional LLM adapter

    User->>UI: Select repository and pull request
    UI->>API: Submit analysis request with Forge context
    API->>API: Validate request and authorize tenant/workspace
    API->>BB: Retrieve PR metadata and changed files
    BB-->>API: PR data, file classifications, base/head references
    API->>BB: Retrieve bounded Python files from relevant snapshots
    BB-->>API: Source files and retrieval gaps
    API->>Parser: Parse source without execution
    Parser-->>API: Absolute/relative imports and parse errors
    API->>Graph: Resolve imports and construct directed graph
    Graph-->>API: Direct/transitive impacts, shortest paths, cycles
    API->>Evidence: Register evidence and calculate deterministic risk
    opt Explicitly linked Jira context is available
        API->>Jira: Retrieve permitted issue context
        Jira-->>API: Issue evidence or visible missing context
    end
    opt AI explanation requested and configured
        API->>LLM: Send bounded deterministic facts (not source code)
        LLM-->>API: Structured explanation candidate
        API->>API: Validate schema, evidence IDs, and claim consistency
    end
    alt LLM unavailable or invalid
        API->>API: Produce deterministic fallback report
    end
    API-->>UI: Status, impacts, graph, evidence, risk, report
    UI-->>User: Render result and uncertainty
```

### Pipeline steps

1. Receive an analysis request from the Forge UI; validate payload and installation/workspace context.
2. Retrieve Bitbucket PR metadata.
3. Retrieve changed-file information and classify additions, modifications, deletions, and renames.
4. Retrieve only bounded Python source files at the relevant head/base commits.
5. Parse source with `ast.parse`; never execute it.
6. Extract absolute and relative imports.
7. Resolve imports to repository files; retain unresolved imports explicitly.
8. Build the directed file dependency graph.
9. Traverse reverse edges with BFS from changed files.
10. Identify direct and transitive dependents.
11. Record shortest dependency paths.
12. Detect cycles, including strongly connected components.
13. Register source-backed evidence for relationships/findings.
14. Optionally retrieve explicitly linked Jira context where authorized.
15. Compute deterministic risk, available/missing factors, adjusted weights, and coverage.
16. Optionally generate a structured AI explanation from deterministic results.
17. Validate its schema, evidence references, and agreement with deterministic data.
18. On timeout, provider failure, or invalid output, return a deterministic fallback.
19. Return analysis status, result, graph, evidence, and safe errors to the dashboard.

## Graph and impact model

- A source file is a node.
- If file **A imports B**, record the directed dependency edge **A → B** (A depends on B).
- A changed file B impacts its dependents by traversing **reverse** edges from B.
- Direct impact has dependency depth 1; transitive impact has depth 2 or greater.
- BFS provides a shortest dependency path; a visited set prevents infinite traversal through cycles.
- Strongly connected components identify mutually reachable import cycles; report the cycle rather than recursing indefinitely.
- BFS traversal is **O(V + E)** per traversal, where V is the visited graph's node count and E its edge count.
- Deleted and renamed paths need comparison against the appropriate base snapshot; if required snapshots cannot be fetched, mark the analysis partial and state why.
- Unresolved imports remain visible with a reason where known; do not silently discard or assert a repository edge.
- This is file-level analysis. Function-level call sites and runtime reachability are out of MVP.

## Risk scoring design

Initial heuristic:

```text
R = 0.30D + 0.20T + 0.20C + 0.15J + 0.15M
```

Each factor is normalized to 0–100:

| Factor | Meaning |
|---|---|
| D | Direct dependency impact. |
| T | Transitive dependency impact. |
| C | Critical component exposure. |
| J | Relevant unresolved Jira issue context (optional). |
| M | Documentation mismatch evidence. |

Exact normalization constants, critical-component policy, and handling of documentation mismatch remain pending evaluation on labelled sample repositories. The score is a heuristic for review prioritization, **not** a probability of production failure.

If some factors are unavailable, omit their weights and proportionally normalize those available:

```text
adjusted_score = sum(weight_i * factor_i) / sum(available_weights)
```

Retain available factors, missing factors, original weights, adjusted weights, coverage, and supporting evidence. If no factors are available, return an unavailable score rather than divide by zero. A 70% coverage threshold is a proposed partial-analysis indicator, not a validated threshold.

| Label | Continuous score interval |
|---|---|
| Low | 0 ≤ R < 30 |
| Medium | 30 ≤ R < 60 |
| High | 60 ≤ R < 80 |
| Critical | 80 ≤ R ≤ 100 |

The continuous boundaries cover the full range without gaps or overlaps; displayed integer scores use the corresponding label.

## API and data contracts

These are **ChangeRadar application endpoints**, not claims about Bitbucket endpoints. Exact response envelopes and authentication middleware remain to be implemented.

| Endpoint | Responsibility | Expected response |
|---|---|---|
| `GET /health` | Liveness check. | Health status. Implemented in the initial scaffold. |
| `GET /api/v1/repositories` | List repositories accessible in authorized installation/workspace context. | `list[RepositorySummary]`. |
| `GET /api/v1/repositories/{workspace}/{repo_slug}/pull-requests` | List/selectable PRs for a repository. | `list[PullRequestSummary]`. |
| `POST /api/v1/analyses` | Start or perform an analysis for a repository/PR. | `AnalysisResult` or accepted-analysis identifier/status. |
| `GET /api/v1/analyses/{analysis_id}` | Retrieve status and summary. | `AnalysisResult`. |
| `GET /api/v1/analyses/{analysis_id}/graph` | Retrieve graph nodes, edges, impacts, and paths. | Graph projection with evidence IDs. |
| `GET /api/v1/analyses/{analysis_id}/report` | Retrieve validated AI explanation or deterministic fallback. | `ReportOutput`. |

### Core schemas

These names define intended responsibilities and key fields. The implementation may refine field types after the contract is reviewed.

| Schema | Responsibility and key fields |
|---|---|
| `RepositorySummary` | Repository identity and display metadata, e.g. `workspace`, `repo_slug`, `full_name`, `default_branch`, `url`. |
| `PullRequestSummary` | PR identity and review metadata, e.g. `id/number`, `title`, `state`, author, source/destination branches, URL. |
| `ChangedFile` | Changed path, `change_type` (`added`, `modified`, `removed`, `renamed`), additions/deletions when available, previous path for rename when available. |
| `DependencyEdge` | `source`, `target`, edge/dependency type, and evidence IDs. Convention: source imports target. |
| `Evidence` | `id`, `source_type`, `reference`, `description`; source-backed rationale for a finding. |
| `ImpactItem` | `path`, `kind` (direct/transitive or other documented classification), shortest path/depth, evidence IDs, test suggestions if any. |
| `RiskResult` | Factors, missing factors, original/adjusted weights, score/label or unavailable state, coverage, evidence IDs. |
| `AnalysisResult` | Analysis ID/status, repository and PR references, changed files, impact items, graph reference, risk, report, warnings/errors, timestamps if available. |
| `AnalysisStatus` | Target values: `pending`, `processing`, `completed`, `partial`, `failed`. |
| `ReportOutput` | Validated explanation, evidence IDs, deterministic risk values copied from engine, fallback indicator, and warnings. |

**Implementation discrepancy:** the current first-pass schema uses `running` instead of target `processing`, and has no `partial` value. Align it before implementing status-bearing analysis APIs. Schema documentation is not a claim that those complete data contracts already exist.

## AI safety and validation

- Request structured JSON; validate with Pydantic.
- Require evidence IDs for factual findings; reject nonexistent IDs.
- Verify structured claims against deterministic graph, impact, and risk results.
- Take risk score and label only from the deterministic engine.
- Reject fabricated dependency relationships; the model cannot create graph edges.
- Treat repository names, source-derived strings, PR descriptions, and Jira text as untrusted prompt content.
- Do not send source code or secrets to the LLM. Send only the minimum bounded deterministic facts needed for explanation.
- Apply a bounded provider timeout and maximum one retry.
- Return a clearly identified deterministic fallback if the provider fails, times out, or returns invalid data.
- Evidence-ID validation alone does not guarantee factual correctness; consistency checks and deterministic source-of-truth rules remain required.
- Provider, retention terms, and data-processing review are unresolved before enabling external AI in a judge-facing deployment.

## Security design

- Never execute analyzed source code; parse source as data.
- Never commit API tokens. Use environment variables or appropriate secure storage, and exclude secret files from version control.
- Validate all external requests, path values, IDs, response shapes, and size limits.
- Authenticate and authorize all operations; verify Forge Invocation Tokens for Forge Remote requests and separately authorize installation/workspace/repository access.
- Enforce tenant and workspace isolation for all data access and in-memory result lookups.
- Request the least-privilege read-only permissions needed; confirm exact permissions and supported API calls before implementation.
- Enforce repository/file count and byte limits before retrieval/parsing. Exact values are TBD based on implementation and sample evaluation.
- Handle parser/API/provider failures safely; do not expose stack traces, tokens, or internal infrastructure detail to users.
- Configure external API and LLM timeouts; restrict outbound connections to explicitly required services.
- Avoid persistent storage of raw repository source. Define result retention and deletion behavior before adding persistence.
- Treat PR descriptions and Jira content as potential prompt-injection inputs; they cannot override system policy or deterministic facts.
- Declare Forge external services and egress as required by the selected Remote design; exact manifest settings require documentation verification.

## Testing strategy and architecture limitations

### Testing strategy

- Unit tests for schemas, parser, absolute/relative import resolution, graph building, traversal, cycle detection, evidence, and risk boundaries.
- Tests for renamed/deleted files and missing base/head snapshots.
- Mocked Bitbucket API integration tests for metadata, pagination/errors, timeouts, and bounded source retrieval.
- Missing-data and graceful-degradation tests.
- FakeLLM tests for success, timeout/failure, malformed schema, nonexistent evidence IDs, and inconsistent claims.
- Prompt-injection tests using hostile PR descriptions/repository text.
- Forge installation and invocation-token validation tests in a non-production test workspace.
- End-to-end test from Forge entry point through result visualization using a real or controlled Bitbucket PR.
- Three labelled low-, medium-, and high-impact scenarios; report dependency and impact precision/recall from the manually reviewed ground truth.

### MVP trade-offs and limitations

- In-memory result storage loses results on restart and assumes one process; this is intentionally a Tier 1 simplification, not a production persistence design.
- Single-process request handling may be insufficient for large repositories; no background queue is in MVP.
- Static import analysis cannot prove runtime use and misses dynamic imports, reflection, runtime injection, generated code, and some package layouts.
- External dependencies, unresolved imports, unsupported languages, inaccessible files, and deleted/renamed snapshot gaps may reduce coverage.
- Test recommendations are heuristic, not coverage guarantees.
- The initial heuristic risk score is uncalibrated; it is not failure probability and must show missing factors.
- Production hardening, broad tenancy testing, rate limits, long-term retention, and scale guarantees remain incomplete until explicitly implemented and tested.

## Unresolved technical decisions

1. Confirm exact Codegeist eligibility/submission details against live Devpost rules (direct page retrieval returned 403 on 2026-12-07).
2. Run Forge installation spike; confirm supported module, context payload, Custom UI graph usability, and distribution configuration.
3. Verify current Bitbucket Cloud APIs, read-only permissions/scopes, pagination, rate limits, and source-snapshot behavior; do not implement from assumed endpoints/scopes.
4. Select FastAPI hosting provider and production egress configuration (Render/Railway are candidates only).
5. Decide whether and how to enable an external LLM after privacy/provider terms review; decide candidate provider.
6. Define configurable repository/file/source size limits based on sample repositories and a measured evaluation.
7. Calibrate risk factor normalization and decide critical-component/documentation-mismatch definitions using labelled scenarios.
8. Define the concrete response envelopes, API authorization model, and retention/deletion policy.
9. Align implemented `AnalysisStatus` enum and schema package layout with the target contract.

The shared schedule target remains **internal MVP 2026-12-19; submission target 2026-12-20 to 2026-12-21; official deadline 2026-12-22 12:00 PM PST / 2026-12-22 8:00 PM UTC / 2026-12-23 1:30 AM IST**. See [decision log](./decision-log.md) and [PRD](./PRD.md).
