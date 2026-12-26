# Security and Architecture Audit

Audit date: 2026-12-08  
Scope: current project files outside `.git`, including ignored local files. The per-file SHA-256 inventory is in [docs/AUDIT_FILE_COVERAGE.tsv](docs/AUDIT_FILE_COVERAGE.tsv).

## Architecture

```text
LANGUAGE:       Markdown, HTML/CSS/JavaScript, Python, Bash, YAML, SVG
RUNTIME:        GitHub Pages/static hosting; browser; GitHub Actions (Python 3.11, Bash)
FRAMEWORK:      None
ARCHITECTURE:   Static developer profile with scheduled asset and README refresh workflows
PERSISTENCE:    Git repository and generated files on the output branch
ASYNC MODEL:    Scheduled and event-driven GitHub Actions
TEST SETUP:     One Python unittest for basic profile assets
FRONTEND:       Markdown-rendered profile and a standalone HTML audio player
MESSAGING:      N/A
ML/DATA:        N/A
ACTIVE DOMAINS: 1, 8, 13, 17, 18, 19
```

There is no application API, database, authentication flow, or message broker in this repository. The public profile is assembled from Markdown and committed SVG assets; workflows fetch external content and commit selected updates.

## Audit Summary

| Domain | CRITICAL | HIGH | MEDIUM | LOW | NIT | Status |
|---|---:|---:|---:|---:|---:|---|
| 1. Coding Principles & Smells | 0 | 0 | 0 | 0 | 0 | Audited |
| 2. SOLID, GRASP & OOP | 0 | 0 | 0 | 0 | 0 | N/A |
| 3. Functional Programming | 0 | 0 | 0 | 0 | 0 | N/A |
| 4. Refactoring | 0 | 0 | 0 | 0 | 0 | N/A |
| 5. Package & Component Principles | 0 | 0 | 0 | 0 | 0 | N/A |
| 6. Design Patterns (GoF) | 0 | 0 | 0 | 0 | 0 | N/A |
| 7. Concurrency Patterns & PoEAA | 0 | 0 | 0 | 0 | 0 | N/A |
| 8. Architecture Principles/Styles | 0 | 0 | 0 | 0 | 0 | Audited |
| 9. DDD Strategic & Tactical | 0 | 0 | 0 | 0 | 0 | N/A |
| 10. Enterprise Integration | 0 | 0 | 0 | 0 | 0 | N/A |
| 11. API Design | 0 | 0 | 0 | 0 | 0 | N/A |
| 12. Database Principles | 0 | 0 | 0 | 0 | 0 | N/A |
| 13. Security & OWASP | 0 | 0 | 2 | 0 | 0 | Audited |
| 14. Auth, AuthZ & Cryptography | 0 | 0 | 0 | 0 | 0 | N/A |
| 15. Performance & Scalability | 0 | 0 | 0 | 0 | 0 | N/A |
| 16. Concurrency & Parallelism | 0 | 0 | 0 | 0 | 0 | N/A |
| 17. Testing Principles | 0 | 0 | 0 | 1 | 0 | Audited |
| 18. DevOps, SRE, 12-Factor, µSvc | 0 | 0 | 1 | 0 | 0 | Audited |
| 19. Frontend, Web Perf & A11y | 0 | 0 | 0 | 1 | 0 | Audited |
| 20. Observability, Data & ML | 0 | 0 | 0 | 0 | 0 | N/A |
| **TOTAL** | **0** | **0** | **3** | **2** | **0** | **GOOD** |

### Fixed in this audit

- Remote verse text is fetched over HTTPS with a same-host redirect check, timeout and response cap, schema-checked, escaped, and inserted between exactly one README marker pair; it is not interpolated into shell syntax or `$GITHUB_ENV`.
- The SVG cache fetcher requires HTTPS and an exact host allowlist, validates the final redirect host, limits responses to 2 MiB, parses XML, and rejects active elements, event attributes, external references, DTDs, and entities.
- GitHub Actions references are pinned to full commit SHAs. The contribution animation is generated with `contents: read`; a separate job holds `contents: write` to publish the output branch.
- Resolved merge-conflict markers in eight cached SVGs; all 29 current SVG assets now parse as XML. The static scan found no script elements, event handlers, JavaScript URLs, or external SVG/CSS references.
- Removed broad local Claude Code permissions for `gh repo *`, wildcard commits, and `git reset --hard`; ignored the local settings file and Python bytecode.
- Updated the main README's generic security section to describe the actual static profile and automation controls.

### Remaining Backlog

1. Existing SVGs include `<foreignObject>` and `<animate>` elements. New downloads containing these elements are rejected, but existing cached assets remain; rendering context was not tested. — Security — MEDIUM — effort S
2. Profile cards and badges load from third-party services and include the public account name. Provider availability and handling of request metadata are outside this repository's control. — Security / privacy — MEDIUM — effort S
3. The README refresh jobs need `contents: write` to publish changes. The token is withheld from fetch and parsing steps and is supplied only to the final push step, but compromised workflow code could still publish repository changes. Keep action SHAs pinned and protect the default branch. — DevOps / security — MEDIUM — effort M
4. The only test checks that three profile documents exist and that at least ten SVG files are present; it does not exercise workflow input handling or publishing. — Testing — LOW — effort S
5. The audio player attempts autoplay on page load, which browsers may block and users may find unexpected. — Frontend — LOW — effort S

### Three things this codebase does well

1. The profile can be published as static content without exposing an application backend.
2. Workflow inputs now have explicit size, origin, schema, and markup checks before they are committed.
3. Many generated profile assets are cached locally, and workflow actions are pinned to immutable commit SHAs.

### Top systemic risk

The profile depends on external content providers and automated repository writes. A compromise in workflow code or a pinned dependency could still publish a repository change. The current allowlists, bounds, SVG validation, step-scoped push token, and separated animation publisher reduce this risk.

### Architecture health

**GOOD** — The repository is a small static profile with no application-side data store or authentication boundary, and no open CRITICAL/HIGH findings were identified in this static review; three MEDIUM risks remain around cached markup, third-party providers, and write-enabled refresh workflows.

## Verification Limits

This was a static review. Tests, builds, the GitHub-hosted workflows, external image rendering, and the media player were not run. The `.m4a` media and `.pyc` bytecode were inventoried by size and SHA-256 only; their contents were not reviewed.
