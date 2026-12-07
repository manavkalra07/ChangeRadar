# ChangeRadar Decision Log

**Status:** Product and architecture baseline
**Last updated:** 2026-12-07
**Hackathon submission deadline:** 2026-12-22, 12:00 PM PST / 2026-12-22, 8:00 PM UTC / 2026-12-23, 1:30 AM IST
**Internal MVP deadline:** 2026-12-19
**Internal submission target:** 2026-12-20 to 2026-12-21

## Contents

- [Hackathon requirements and planning dates](#hackathon-requirements-and-planning-dates)
- [Category, bonuses, judging, and checklist](#category-bonuses-judging-and-checklist)
- [Feature priorities](#feature-priorities)
- [Architectural decisions](#architectural-decisions)
- [Future decision sessions](#future-decision-sessions)

## Hackathon requirements and planning dates

The following is the project’s working competition baseline, recorded on 2026-12-07 from the supplied official-source brief and the official source links below. The Devpost pages returned HTTP 403 to direct retrieval in this environment; the owner should recheck the live rules and submission form before submission. The Forge documentation pages were accessible. Do not treat internal target dates or this project interpretation as official competition rules.

| Item | Working baseline |
|---|---|
| Registration/submission period begins | 2026-10-27 |
| Official submission deadline | 2026-12-22 at 12:00 PM PST |
| Equivalent deadline | 2026-12-22 at 8:00 PM UTC; 2026-12-23 at 1:30 AM IST |
| Total prize pool | $120,000 |
| Internal MVP deadline | 2026-12-19 |
| Internal submission target | 2026-12-20 to 2026-12-21 |

### Official sources

Use the live rules and event page as the authority for eligibility, deadlines, categories, judging, and submission requirements:

- [Codegeist 2026 rules](https://codegeist2026.devpost.com/rules)
- [Codegeist 2026 event page](https://codegeist2026.devpost.com/)
- [Atlassian Forge](https://developer.atlassian.com/platform/forge/)
- [Distribute Forge apps](https://developer.atlassian.com/platform/forge/distribute-your-apps/)
- [Forge Bitbucket modules index](https://developer.atlassian.com/platform/forge/manifest-reference/modules/index-bitbucket/)
- [Bitbucket repository pull request action module](https://developer.atlassian.com/platform/forge/manifest-reference/modules/bitbucket-repository-pull-request-action/)
- [Forge Remote essentials](https://developer.atlassian.com/platform/forge/remote/essentials/)
- [Forge Remote manifest configuration](https://developer.atlassian.com/platform/forge/manifest-reference/remotes/)

Direct Devpost page verification was unavailable (403); competition-specific details above are retained from the provided project brief and require a final manual confirmation against the live pages. Forge docs confirm Forge is Atlassian’s app platform, describe Bitbucket modules, and document Forge Remote invocation-token validation and external service declaration; exact implementation/configuration still requires a spike.

## Category, bonuses, judging, and checklist

### Category

Available categories in the project brief:

1. Apps for Software Teams — **selected**
2. Apps for Business Teams
3. Apps for Specialized Industries

ChangeRadar is designed for software developers, pull-request reviewers, and engineering leads. Its workflow analyzes Bitbucket pull requests and explains possible code impact, making Apps for Software Teams the closest fit.

### Optional bonus prizes

These are optional, not MVP requirements:

- Best Agents: Rovo and Assignable Agents.
- Best app with Atlassian MCP.
- Best apps with Teamwork Graph integration.
- Best Marketplace published app.

Do not add bonus integrations or Marketplace publication ahead of a working Tier 1 MVP.

### Mandatory technology / distribution baseline

- Build the application using Atlassian Forge and integrate with at least one supported Atlassian product or capability; Bitbucket is the primary integration.
- Forge must participate in the actual user workflow, not be an unrelated placeholder.
- Provide a working installation link accessible to judges. Forge’s distribution documentation distinguishes contributor-only installation from sharing via an installation link; production deployment and the appropriate sharing configuration must be verified.
- Marketplace publication is not mandatory for the main competition baseline.
- Forge LLM features are optional. ChangeRadar’s explanation provider is independently optional; deterministic analysis remains authoritative.
- Move functional Forge integration and the working installation link from Tier 2 to Tier 1.

### Submission checklist

- [ ] Complete Devpost registration.
- [ ] Create/verify Atlassian developer account.
- [ ] Build a working Forge application.
- [ ] Implement functional Bitbucket integration.
- [ ] Deploy the Forge app to production.
- [ ] Obtain a judge-accessible installation link.
- [ ] Test installation in a separate eligible workspace.
- [ ] Write detailed configuration and testing instructions.
- [ ] Complete the project description.
- [ ] Explain Forge and Atlassian integration.
- [ ] Select the correct category.
- [ ] Prepare bonus-prize write-ups, if applicable.
- [ ] Publish a public YouTube demonstration video under five minutes.
- [ ] Confirm original work and third-party licensing compliance.
- [ ] Prepare English submission materials.
- [ ] Complete and submit the Devpost entry before the deadline.
- [ ] Maintain a clean GitHub repository and README as internal deliverables (useful project hygiene; not represented here as an explicitly mandatory official rule).

### Judging criteria

The five criteria are treated as equally weighted (20% each in the supplied event brief); reconfirm weights in the live rules.

| Criterion | How ChangeRadar intends to address it |
|---|---|
| Technological implementation | Demonstrate a non-trivial, end-to-end Forge + Bitbucket flow backed by reproducible static analysis. |
| Design | Deliver a coherent Forge entry point and readable interactive graph with evidence and visible uncertainty. |
| Potential impact | Show how reviewers can identify likely affected modules and tests sooner, without claiming guaranteed outcomes. |
| Innovation and idea | Focus on explainable impact analysis, keeping deterministic dependency discovery separate from AI explanation. |
| Presentation | Show a real pull request from selection through evidence-backed results and clearly explain scope and limitations. |

## Feature priorities

### Tier 1 — Mandatory MVP

- FastAPI backend and Pydantic request/response schemas.
- Bitbucket pull-request metadata and changed-file retrieval/classification.
- Python AST import extraction and internal import resolution.
- NetworkX directed dependency graph.
- Direct/transitive impact analysis, shortest paths, and circular dependency handling.
- Evidence registry and explainable risk scoring, including missing-data handling.
- Schema-validated AI report and deterministic fallback.
- Basic React dashboard and interactive dependency graph.
- Functional Forge integration and working Forge installation link.
- Judge-accessible backend deployment.
- Three manually labelled evaluation scenarios and measured precision/recall.
- README and documented limitations.

### Tier 2 — After Tier 1 works

- Jira issue matching using explicit issue keys.
- SQLite persistence; SQLAlchemy and Alembic.
- Docker packaging.
- Separately hosted frontend, if necessary.
- Additional dashboard polish.
- Detailed `TESTING.md` and `SECURITY.md`.

Basic testing instructions, security controls, and accessible deployment remain MVP obligations even if the optional documents/tooling above are cut.

### Tier 3 — Stretch

- Confluence integration.
- PostgreSQL or Supabase migration.
- Function-level dependency or call-site analysis.
- Test-coverage-based recommendations.
- Historical risk calibration.
- Rovo, Atlassian MCP, Teamwork Graph integrations.
- Marketplace publication.

## Architectural decisions

Each ADR records the decision date, status, context, decision, reason, alternatives, trade-offs, and condition for revisiting. These are accepted product/architecture choices for the MVP plan; acceptance does not mean implementation is complete. Cross-document detail: [PRD](./PRD.md) and [architecture](./ARCHITECTURE.md).

### ADR-001 — FastAPI backend

- **Date:** 2026-12-07
- **Status:** Accepted; initial skeleton implemented.
- **Context:** The product needs a typed HTTP service for analysis orchestration.
- **Decision:** Use FastAPI with Pydantic schemas and Pydantic Settings.
- **Reason:** Python aligns with the AST analysis implementation and supports an explicit API contract.
- **Alternatives considered:** Node/TypeScript API; framework-free Python service.
- **Trade-offs:** Python simplifies analysis but adds a separately deployed service beside Forge.
- **Revisit when:** Forge-only compute or a different platform constraint is proven preferable.

### ADR-002 — Modular monolith

- **Date:** 2026-12-07
- **Status:** Accepted.
- **Context:** MVP scope and schedule do not justify distributed services.
- **Decision:** Implement separable modules in one backend deployment.
- **Reason:** Lower operational complexity while keeping boundaries testable.
- **Alternatives considered:** Microservices; a single unstructured module.
- **Trade-offs:** One deployable unit, with fewer independent scaling choices.
- **Revisit when:** Measured load, team ownership, or deployment constraints require independent services.

### ADR-003 — Python-only static analysis

- **Date:** 2026-12-07
- **Status:** Accepted for MVP.
- **Context:** Import resolution and language semantics differ substantially across languages.
- **Decision:** Analyze Python source only in the MVP.
- **Reason:** Bound scope and validate one dependency-analysis approach first.
- **Alternatives considered:** Multi-language MVP; begin with a non-Python language.
- **Trade-offs:** Repositories containing other languages receive partial coverage.
- **Revisit when:** Python analysis is evaluated and a second language has a concrete user need.

### ADR-004 — AST parsing, not LLM code analysis

- **Date:** 2026-12-07
- **Status:** Accepted.
- **Context:** Dependencies must be reproducible and verifiable.
- **Decision:** Parse Python with `ast` without executing source; do not ask an LLM to discover import edges.
- **Reason:** AST provides a deterministic, inspectable basis and avoids executing untrusted code.
- **Alternatives considered:** Regex-only imports; LLM-only source analysis; executing/importing repository modules.
- **Trade-offs:** Dynamic/runtime relationships are missed.
- **Revisit when:** A safe, evaluated complementary technique is proposed; it cannot replace evidenced deterministic relationships silently.

### ADR-005 — NetworkX graph engine

- **Date:** 2026-12-07
- **Status:** Accepted for MVP; dependency not yet implemented.
- **Context:** Analysis needs directed traversal and cycle detection.
- **Decision:** Represent file imports in a NetworkX directed graph.
- **Reason:** It provides established graph operations for traversal and strongly connected components.
- **Alternatives considered:** Handwritten graph algorithms; another graph library.
- **Trade-offs:** Adds a dependency and requires explicit limits for large graphs.
- **Revisit when:** Evaluation shows unacceptable behavior or deployment constraints.

### ADR-006 — Deterministic analysis is source of truth

- **Date:** 2026-12-07
- **Status:** Accepted.
- **Context:** Explanations must not invent code relationships.
- **Decision:** Parser, resolver, graph, evidence registry, and risk engine own findings; AI cannot add dependencies or alter deterministic scores.
- **Reason:** Enables reproducibility and evidence-based review.
- **Alternatives considered:** AI-first analysis; AI-selected risk labels.
- **Trade-offs:** More deterministic plumbing; less open-ended output.
- **Revisit when:** Never for dependency truth; presentation behavior may evolve without changing this invariant.

### ADR-007 — LLM restricted to explanation

- **Date:** 2026-12-07
- **Status:** Accepted; provider unresolved.
- **Context:** Users may benefit from concise natural-language summaries, but model output can be unreliable.
- **Decision:** Use a provider-independent adapter (candidate providers: OpenAI or Gemini) to explain precomputed facts only; validate output with Pydantic; use FakeLLM in tests.
- **Reason:** Keeps provider choice replaceable and factual analysis auditable.
- **Alternatives considered:** No LLM; direct provider coupling; model-authored findings.
- **Trade-offs:** Provider cost, privacy review, latency, and fallback complexity.
- **Revisit when:** Privacy, budget, or provider evaluation identifies a better option.

### ADR-008 — Forge is mandatory integration layer

- **Date:** 2026-12-07
- **Status:** Accepted; implementation pending.
- **Context:** Forge is required by the working Codegeist eligibility brief, not an optional wrapper.
- **Decision:** Make a Bitbucket Forge surface part of the end-to-end product workflow, with a working judge installation link.
- **Reason:** Meets the stated platform requirement and places impact analysis in the user's pull-request context.
- **Alternatives considered:** Standalone web app with nominal Forge link; Forge integration deferred.
- **Trade-offs:** Adds Forge packaging, auth, distribution, and cross-service security work to MVP.
- **Revisit when:** Live competition rules change; do not remove without validating eligibility.

### ADR-009 — Bitbucket is primary product integration

- **Date:** 2026-12-07
- **Status:** Accepted.
- **Context:** The problem centers on pull-request changes and dependency impacts.
- **Decision:** Integrate Bitbucket Cloud first; defer Jira and Confluence.
- **Reason:** Bitbucket provides the PR and changed-file workflow needed to demonstrate core value.
- **Alternatives considered:** Jira-first; multi-product integration from the start.
- **Trade-offs:** Initial value is limited to Bitbucket Cloud and supported Python sources.
- **Revisit when:** Core flow works and another integration is supported by user evidence.

### ADR-010 — Evidence-backed risk scoring

- **Date:** 2026-12-07
- **Status:** Accepted as a proposed heuristic; calibration pending.
- **Context:** Reviewers need to understand why a result has a particular risk level.
- **Decision:** Compute a deterministic score from normalized factors, retain original/adjusted weights, coverage, missing factors, and evidence.
- **Reason:** Makes the score inspectable and supports missing-data handling.
- **Alternatives considered:** Opaque model score; unweighted count; no score.
- **Trade-offs:** Heuristic weights may not predict real outcomes; score must not be presented as failure probability.
- **Revisit when:** Labelled scenarios provide evidence for changing factors or weights.

### ADR-011 — Normalize risk for missing factors

- **Date:** 2026-12-07
- **Status:** Accepted; exact factor normalization pending evaluation.
- **Context:** Optional factors may be unavailable, especially Jira and documentation context.
- **Decision:** Remove unavailable weights and proportionally normalize available factors; return unavailable if none are available.
- **Reason:** Avoid treating missing evidence as zero risk and avoid division by zero.
- **Alternatives considered:** Score missing factors as zero; block analysis if any factor is missing.
- **Trade-offs:** Scores computed with different factor sets are less directly comparable; expose coverage and missing factors.
- **Revisit when:** Evaluation suggests a more interpretable missing-data model.

### ADR-012 — In-memory initial results

- **Date:** 2026-12-07
- **Status:** Accepted for MVP.
- **Context:** Persistence is not necessary to demonstrate one analysis workflow and adds data-retention obligations.
- **Decision:** Keep analysis results in memory initially; treat SQLite/SQLAlchemy/Alembic as Tier 2.
- **Reason:** Minimize implementation time and avoid storing source-derived data unnecessarily.
- **Alternatives considered:** SQLite from day one; PostgreSQL/Supabase.
- **Trade-offs:** Results are lost on process restart and not shared across instances; one process is assumed for MVP.
- **Revisit when:** User workflows require history or deployment scaling requires shared state.

### ADR-013 — Defer Confluence and bonus integrations

- **Date:** 2026-12-07
- **Status:** Accepted for MVP.
- **Context:** Bonus categories and adjacent products can expand scope without proving core pull-request impact analysis.
- **Decision:** Keep Confluence, Rovo, Atlassian MCP, Teamwork Graph, and Marketplace publication out of Tier 1.
- **Reason:** Protect delivery of the mandatory Bitbucket workflow.
- **Alternatives considered:** Pursue one or more bonuses before completing MVP.
- **Trade-offs:** No bonus-prize eligibility or cross-product context in initial release.
- **Revisit when:** Core MVP is demonstrably complete and remaining time supports a reliable integration.

### ADR-014 — Forge Custom UI pull-request action

- **Date:** 2026-12-07
- **Status:** Proposed; verify with Forge installation spike.
- **Context:** MVP needs a user-initiated entry point with repository and PR context.
- **Decision:** Start with the Bitbucket `bitbucket:repoPullRequestAction` module and Custom UI. The official module reference describes a pull-request more-actions item that opens a modal. Evaluate the repository pull-request card and repository main menu page as alternatives if the analysis UI/graph needs more room.
- **Reason:** It is a context-specific, straightforward launch action for analyzing the current PR.
- **Alternatives considered:** Pull-request card in the sidebar; repository main-menu page; workspace-level page.
- **Trade-offs:** Modal space may constrain an interactive graph; exact Forge module support and context payload must be tested before committing implementation details.
- **Revisit when:** The spike confirms module behavior, request context, graph usability, and judge installation experience.

## Future decision sessions

Add a row for each future decision. Keep this table current when an ADR is added, superseded, or revisited.

| Date | Decision | Reason | Status | Revisit condition |
|---|---|---|---|---|
| TBD | TBD | TBD | Open | TBD |

Related requirements and target design: [PRD](./PRD.md) · [architecture](./ARCHITECTURE.md).
