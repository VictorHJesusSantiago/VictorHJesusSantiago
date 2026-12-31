<div id="top" align="center">
  <a href="README.md"><img height="26" src="https://img.shields.io/badge/🇺🇸 EN-English-0079FF?style=flat-square&labelColor=090C12"/></a>&nbsp;
  <a href="README_PT.md"><img height="26" src="https://img.shields.io/badge/🇧🇷 PT-Português-009C3B?style=flat-square&labelColor=090C12"/></a>&nbsp;
  <a href="README_ES.md"><img height="26" src="https://img.shields.io/badge/🇪🇸 ES-Español-C60B1E?style=flat-square&labelColor=090C12"/></a>
</div>

<img src="assets/readme/banner-header-new.svg" width="100%"/>

<div align="center">
  <img src="assets/readme/typing-en.svg"/><br/><br/>
  <a href="https://linkedin.com/in/victor-henrique-de-jesus-santiago/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>&nbsp;
  <a href="mailto:victorhenriquedejesussantiago@gmail.com"><img src="https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>&nbsp;
  <a href="https://instagram.com/victorhjsantiago/"><img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white"/></a>&nbsp;
  <a href="https://github.com/VictorHJesusSantiago"><img src="https://img.shields.io/badge/GitHub-090C12?style=for-the-badge&logo=github&logoColor=0079FF"/></a>&nbsp;
  <a href="https://victorhjesussantiago.github.io/VictorHJesusSantiago/music-player.html"><img src="https://img.shields.io/badge/🎵_BGM-Only_Time-0079FF?style=for-the-badge&labelColor=090C12"/></a>
</div>

---

<!-- VERSE -->Deuteronomy 10:8 — At that time the Lord set apart the tribe of Levi to carry the ark of the Lord’s covenant, to stand before the Lord to serve him, and to formulate blessings in his name, as they do to this very day\.<!-- /VERSE -->

## 📑 Table of Contents

<details>
<summary>Click to expand / collapse this section</summary>

- [Overview](#overview)
- [System Architecture](#systemarchitecture)
- [Technology Stack](#technologystack)
- [Design Patterns Applied](#designpatternsapplied)
- [Project Structure](#projectstructure)
- [System Modules](#systemmodules)
- [Business Rules](#businessrules)
- [Functional Requirements](#functionalrequirements)
- [Non-Functional Requirements](#nonfunctionalrequirements)
- [Data Model](#datamodel)
- [System Flows](#systemflows)
- [Security](#security)
- [Installation & Execution](#installationexecution)
- [Automated Tests](#automatedtests)
- [Metrics & Monitoring](#metricsmonitoring)
- [Known Limitations](#knownlimitations)

</details>


## 🌟 Overview

<details>
<summary>Click to expand / collapse this section</summary>

Project purpose, supported workflows, and implementation details are described in the existing project documentation and module list.

</details>


## 🏗️ System Architecture

<details>
<summary>Click to expand / collapse this section</summary>

The exact runtime boundaries and integrations are project-specific. The diagram below is a reading guide; use the source and configuration as the authority.

```mermaid
flowchart TB
  UI["User interface or CLI"] --> APP["Application"]
  APP --> DOMAIN["Project modules"]
  DOMAIN --> DATA["Configured storage or adapters"]
```

### Architecture Layers

```mermaid
flowchart LR
  A[Presentation] --> B[Application] --> C[Domain] --> D[Infrastructure]
```

</details>


## 🛠️ Technology Stack
<details>
<summary>Click to expand / collapse this section</summary>

<div align="center">
  <img src="assets/readme/skills-backend.svg"/><br/>
  <img src="assets/readme/skills-frontend.svg"/>
  <img src="assets/readme/skills-databases.svg"/><br/>
  <img src="assets/readme/skills-tools.svg"/>
  &nbsp;<img src="https://img.shields.io/badge/Mapbox-000000?style=flat-square&logo=mapbox&logoColor=white"/>
  &nbsp;<img src="https://img.shields.io/badge/H2-090C12?style=flat-square&logo=databricks&logoColor=0079FF"/>
</div>

---

</details>
## 🎨 Design Patterns Applied

<details>
<summary>Click to expand / collapse this section</summary>

Only patterns evident in the source should be considered implemented. Review the named modules and their responsibilities before extending the design.

| Pattern | Where | Rationale |
|---|---|---|
| Module separation | Project packages or components | Makes responsibilities discoverable. |
| Validation | Input or domain boundary, when present | Rejects invalid values before processing. |

</details>


## 📁 Project Structure

<details>
<summary>Click to expand / collapse this section</summary>

The repository tree below is a high-level guide. Existing project-specific structure notes remain authoritative.

```text
project-root/
├── application source
├── configuration and data
├── tests or verification tools, when present
├── README.md
├── README_PT.md
└── README_ES.md
```

</details>

## 📦 System Modules

<details>
<summary>Click to expand / collapse this section</summary>

Consult the existing feature list and source packages for the concrete modules in this repository.

| Area | Responsibility |
|---|---|
| Core workflows | See the existing project-specific feature list. |
| Configuration and persistence | See the runtime configuration and source. |
| User interface or API | See the entry points present in this repository. |

</details>


## 💼 Business Rules

<details>
<summary>Click to expand / collapse this section</summary>

Business rules are enforced by the relevant domain services, validators, or command handlers. Refer to the existing feature documentation for project-specific rules.

| ID | Rule | Enforcement |
|---|---|---|
| BR-01 | Validate input before changing state. | Relevant module validator or service. |
| BR-02 | Apply only transitions supported by the project workflow. | Domain or application layer. |

</details>


## ✅ Functional Requirements

<details>
<summary>Click to expand / collapse this section</summary>

Use the feature descriptions already documented in this README as the functional scope. No additional capability is implied by this summary.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| RF-01 | Start through a documented project entry point. | High | Documented |
| RF-02 | Provide the workflows listed in this README. | High | See implementation |
| RF-03 | Validate applicable input. | Medium | See implementation |

</details>


## ⚡ Non-Functional Requirements

<details>
<summary>Click to expand / collapse this section</summary>

Runtime, deployment, and data-handling requirements depend on the project configuration. Verify them in the source and deployment files.

| ID | Category | Requirement | Target |
|---|---|---|---|
| RNF-01 | Portability | Use a supported runtime version. | Project manifest |
| RNF-02 | Security | Store deployment secrets outside source code. | Environment configuration |
| RNF-03 | Reliability | Back up persistent data when the application uses storage. | Deployment policy |

</details>


## 🗄️ Data Model

<details>
<summary>Click to expand / collapse this section</summary>

The data representation varies by module. Check the configured database, files, and domain types for the complete schema.

### Entity-Relationship Diagram

```mermaid
erDiagram
  APPLICATION ||--o{ RECORD : handles
  RECORD {
    string id
    string status
  }
```

</details>


## 🔄 System Flows

<details>
<summary>Click to expand / collapse this section</summary>

The diagram illustrates a common request path. Actual steps depend on the selected module and configured adapters.

```mermaid
sequenceDiagram
autonumber
actor User
participant App as Application
participant Store as Configured store
User->>App: Submit input
App->>App: Validate and apply module rules
App->>Store: Read or write when required
Store-->>App: Result
App-->>User: Response
```

</details>


## 🔐 Security

<details>
<summary>Click to expand / collapse this section</summary>

This repository publishes a static profile. It has no application API, user authentication, or server-side database.

### Implemented Controls

| Control | Implementation | Effect |
|---|---|---|
| Workflow actions | Third-party actions are pinned to commit SHAs. | Prevents a tag update from silently changing the selected action code. |
| Verse update | HTTPS request with timeout, response-size and schema checks; output is escaped before insertion. | Keeps remote text out of shell syntax and limits the inserted content. |
| Cached SVGs | Exact HTTPS host allowlist, redirect checks, 2 MiB cap, XML validation, and rejection of active elements and external references. | Prevents unchecked remote markup from being committed as a profile asset. |
| Workflow permissions | Explicit `contents` scope; the contribution generator is read-only and only its publisher writes the `output` branch. README refresh jobs receive write permission to commit their generated changes. | Keeps the animation generator away from repository write credentials and documents the remaining write-enabled automation. |

### Known Security Limitations

> [!WARNING]
> Review the external services and GitHub Actions permissions before changing profile automation.

| Limitation | Risk | Mitigation path |
|---|---|---|
| README cards and badges load from third-party providers. | Providers receive the public account name and can become unavailable. | Remove external cards or replace them with committed local assets if that data flow is not acceptable. |
| Existing SVGs include animation and `foreignObject` elements. | Their rendering behavior depends on the host and browser context. | Review rendering before replacing them; the refresh script rejects these elements in new downloads. |
| Scheduled update workflows need `contents: write` to publish changes. | A compromised workflow dependency could update the repository. | Keep actions pinned, restrict write permission to publish jobs, and use branch protection. |

</details>


## 🚀 Installation & Execution

<details>
<summary>Click to expand / collapse this section</summary>

Use the runnable commands already documented in this README and the repository's build files. Configure local secrets and services before starting the application.

### Prerequisites

Use the runtime version declared in the project manifest.

### Build

```sh
# Run the build command documented above or in the repository scripts
```

### Execution

```sh
# Use the project-specific startup command documented in this README
```

</details>


## 🧪 Automated Tests

<details>
<summary>Click to expand / collapse this section</summary>

Run the test or verification commands defined by the project manifest and existing scripts. A test suite's presence does not imply it was run during this documentation update.

### Test Architecture

Test locations and commands are project-specific. Inspect the repository's test directories and build scripts.

### Running the Tests

```sh
# Use the test command defined by the project manifest or verification script
```

| Check | Expected evidence |
|---|---|
| Startup | Application starts with documented configuration. |
| Main workflow | A documented project workflow completes. |

</details>


## 📊 Metrics & Monitoring

<details>
<summary>Click to expand / collapse this section</summary>

Use the project's existing logs, health endpoints, and runtime diagnostics. No unverified performance figures are asserted here.

| Signal | Source |
|---|---|
| Process health | Runtime or health endpoint, if present |
| Application events | Project logs |
| Storage state | Configured database or files, if present |

</details>


## ⚠️ Known Limitations

<details>
<summary>Click to expand / collapse this section</summary>

> [!IMPORTANT]
> Known gaps depend on the current implementation and deployment configuration. Review existing project notes and verify external integrations before relying on them.

| Category | Issue | Status |
|---|---|---|
| Environment | Runtime and optional services vary by machine. | Verify locally |
| Data | Backup and retention depend on configured storage. | Deployment-specific |
| Scope | Feature availability follows the current implementation. | See source |

> [!TIP]
> Confirm configuration and external integrations before using real data.

</details>


---

<div align="center">
  <b>"For of Him and through Him and to Him are all things, to whom be glory forever. Amen."</b><br/>
  <i>Romans 11:36</i><br/><br/>
  <sub>Built with ☕ and faith · <b>Victor Henrique de Jesus Santiago</b></sub><br/><br/>
  <a href="#top">↑ BACK TO TOP</a>
</div>

### 👤 About Me

<img align="right" alt="coding" width="265" src="https://64.media.tumblr.com/d9ba01e37d6d828041b316d1ab716146/e45d5ed82ed0b527-6f/s640x960/7c3a61067f54e3bd7134b8f86494589cf60134be.gif"/>

I'm a **FullStack Developer** from Brazil 🇧🇷, passionate about building robust, clean, and purposeful software. I hold a degree in **Systems Analysis and Development (ADS)** from IFPR Campus Irati and I'm constantly expanding my knowledge. My journey covers the **complete software development cycle**: from backend APIs with Java and Spring Boot, to cross-platform applications with C# and .NET, web front-ends, and relational databases. I believe great software is built with discipline, deep architectural understanding, and genuine care for the end user.

- 🎓 **ADS Graduate** — IFPR Campus Irati
- 🌱 Currently deepening: **C#**, **.NET** & **Clean Architecture**
- 🔭 Always improving: **Java**, **Spring Boot** & **C#**
- 💬 Ask me about **REST APIs**, **Software Architecture** & **Design Patterns**
- ✝️ *"Whatever you do, do it heartily, as to the Lord and not to men."* — Colossians 3:23

<br clear="right"/>

---

### 🗂️ Projects

<details>
<summary><b>🏦 bank_system</b> &nbsp; <img src="https://img.shields.io/badge/COBOL-5C5C5C?style=flat-square" height="18"/> <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" height="18"/> &nbsp; — Enterprise banking system with Python GUI & automated test suite</summary>
<br/>
COBOL business logic layer + Python GUI frontend + full automated test suite. Enterprise-grade architecture from the ground up.<br/>
<a href="https://github.com/VictorHJesusSantiago/bank_system">→ View Repository</a>
</details>

<details>
<summary><b>👁️ Gym Execution</b> &nbsp; <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" height="18"/> &nbsp; — Fitness app with computer vision for real-time movement analysis</summary>
<br/>
Real-time pose estimation via computer vision to analyze gym exercises and count reps — TypeScript from end to end.<br/>
<a href="https://github.com/VictorHJesusSantiago/Gym_execution">→ View Repository</a>
</details>

<details>
<summary><b>🧮 CompendioCalc</b> &nbsp; <img src="https://img.shields.io/badge/C%23-178600?style=flat-square&logo=csharp&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/.NET-512BD4?style=flat-square&logo=dotnet&logoColor=white" height="18"/> &nbsp; — Cross-platform scientific calculator with .NET MAUI Blazor Hybrid</summary>
<br/>
One C# codebase running on desktop and mobile via .NET MAUI Blazor Hybrid — scientific calculator with a clean native UI.<br/>
<a href="https://github.com/VictorHJesusSantiago/CompendioCalc">→ View Repository</a>
</details>

<details>
<summary><b>🔒 Hybrid Cipher</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> &nbsp; — RSA + AES hybrid encryption with full Swing desktop GUI</summary>
<br/>
RSA + AES hybrid encryption implemented in Java with a complete Swing desktop interface — applied cryptography in practice.<br/>
<a href="https://github.com/VictorHJesusSantiago/programa_criptografico_chaves">→ View Repository</a>
</details>

<details>
<summary><b>🌱 CoopVale</b> &nbsp; <img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" height="18"/> &nbsp; — Cooperative e-commerce with real PIX + card payments & async webhooks</summary>
<br/>
Full cooperative e-commerce platform: real PIX + card payment integration, async webhook flows, session-based auth.<br/>
<a href="https://github.com/VictorHJesusSantiago/CoopVale">→ View Repository</a>
</details>

<details>
<summary><b>🚀 Workshop Spring Boot 3</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/Spring-6DB33F?style=flat-square&logo=spring&logoColor=white" height="18"/> &nbsp; — Production-grade RESTful API: entities, repositories, services, exception handling</summary>
<br/>
Complete Spring Boot 3 + JPA REST API with layered architecture: entities, repositories, services, proper exception handling.<br/>
<a href="https://github.com/VictorHJesusSantiago/workshop-springboot3-jpa">→ View Repository</a>
</details>

<details>
<summary><b>♟️ Chess System</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> &nbsp; — Complete chess engine in terminal — layered OOP, check/checkmate/stalemate</summary>
<br/>
Full chess game in the Java terminal with move validation, check/checkmate/stalemate detection, and layered OOP architecture.<br/>
<a href="https://github.com/VictorHJesusSantiago/chess_system_java">→ View Repository</a>
</details>

<details>
<summary><b>♿ AcessoTrip</b> &nbsp; <img src="https://img.shields.io/badge/HTML-E34F26?style=flat-square&logo=html5&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/JS-F7DF1E?style=flat-square&logo=javascript&logoColor=black" height="18"/> &nbsp; — Accessible tourism prototype with WAI-ARIA & Mapbox routing</summary>
<br/>
Tourism web prototype with full WAI-ARIA accessibility compliance and Mapbox route planning — great UX for everyone.<br/>
<a href="https://github.com/VictorHJesusSantiago/AcessoTrip">→ View Repository</a>
</details>

<details>
<summary><b>🛍️ Lojinha Local</b> &nbsp; <img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/SQLAlchemy-CC0000?style=flat-square" height="18"/> &nbsp; — Full-featured mini e-commerce with auth, CRUD & image upload</summary>
<br/>
Complete mini e-commerce: user auth with Bcrypt, product CRUD, image uploads, and SQLAlchemy ORM — Flask from scratch.<br/>
<a href="https://github.com/VictorHJesusSantiago/lojinha_local">→ View Repository</a>
</details>

<details>
<summary><b>🗃️ Demo DAO JDBC</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" height="18"/> &nbsp; — Classic DAO pattern with full CRUD via pure JDBC</summary>
<br/>
DAO (Data Access Object) pattern with complete CRUD via raw JDBC — no ORM, just deep SQL and Java persistence fundamentals.<br/>
<a href="https://github.com/VictorHJesusSantiago/demo_dao_jdbc">→ View Repository</a>
</details>

<details>
<summary><b>🎨 Doodlz</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" height="18"/> &nbsp; — Android multi-touch drawing app with accelerometer & color palette</summary>
<br/>
Native Android drawing app with multi-touch canvas, accelerometer-triggered clear action, and a full color palette system.<br/>
<a href="https://github.com/VictorHJesusSantiago/doodlz">→ View Repository</a>
</details>

<details>
<summary><b>📸 AppCamera</b> &nbsp; <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" height="18"/> &nbsp; — Native Android camera capture via MediaStore Intents</summary>
<br/>
Android app for native photo and video capture using MediaStore Intents — direct OS-level media integration, no libraries.<br/>
<a href="https://github.com/VictorHJesusSantiago/appcamera">→ View Repository</a>
</details>

<details>
<summary><b>🌐 Institutional Website</b> &nbsp; <img src="https://img.shields.io/badge/HTML-E34F26?style=flat-square&logo=html5&logoColor=white" height="18"/> <img src="https://img.shields.io/badge/CSS-1572B6?style=flat-square&logo=css3&logoColor=white" height="18"/> &nbsp; — Responsive site with portfolio, team & contact form</summary>
<br/>
Responsive institutional website with portfolio gallery, team section, and contact form — from Figma design to live deployment.<br/>
<a href="https://github.com/VictorHJesusSantiago/trabalhos-do-curso">→ View Repository</a>
</details>

<div align="center">
<a href="https://github.com/VictorHJesusSantiago?tab=repositories"><img src="https://img.shields.io/badge/→ View all 28 repositories-090C12?style=for-the-badge&logo=github&logoColor=0079FF"/></a>
</div>

---

### 📊 GitHub Stats

<div align="center">
<table width="100%"><tr>
<td width="55%" align="center"><img src="https://github-stats-extended.vercel.app/api?username=VictorHJesusSantiago&show_icons=true&theme=tokyonight&title_color=0079FF&icon_color=0079FF&border_color=0079FF&hide_border=false&count_private=true" width="100%"/></td>
<td width="45%" align="center"><img src="https://github-stats-extended.vercel.app/api/top-langs/?username=VictorHJesusSantiago&layout=compact&theme=tokyonight&title_color=0079FF&border_color=0079FF&hide_border=false&langs_count=8" width="100%"/></td>
</tr></table>

<table width="100%"><tr>
<td align="center"><img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=VictorHJesusSantiago&theme=tokyonight" width="100%"/></td>
<td align="center"><img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=VictorHJesusSantiago&theme=tokyonight" width="100%"/></td>
<td align="center"><img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=VictorHJesusSantiago&theme=tokyonight" width="100%"/></td>
</tr></table>

<table width="100%"><tr>
<td width="60%" align="center"><img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=VictorHJesusSantiago&theme=tokyonight" width="100%"/></td>
<td width="40%" align="center"><img src="https://streak-stats.demolab.com?user=VictorHJesusSantiago&theme=tokyonight&hide_border=false&ring=0079FF&fire=00D4FF&currStreakLabel=0079FF&border=0079FF&locale=en&date_format=j%20M%5B%20Y%5D" width="100%"/></td>
</tr></table>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=VictorHJesusSantiago&bg_color=1a1a2e&color=D4AF37&line=D4AF37&point=ffffff&area=true&hide_border=true&custom_title=Contribution%20History" width="96%"/><br/>
<img src="https://raw.githubusercontent.com/VictorHJesusSantiago/VictorHJesusSantiago/output/github-contribution-grid-snake-dark.svg" width="96%"/>
</div>
<img src="assets/readme/banner-footer-new.svg" width="100%"/>
