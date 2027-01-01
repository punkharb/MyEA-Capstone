# MyEA

**AI-assisted enterprise architecture baseline modeling with TOGAF 10 and ArchiMate 4**

Capstone project, group G13 · CSC498–499 · formerly EAFlow

[Prototype](#prototype) · [Scope](EAFlow_Project_Scope_G13_Phase1.md) · [Specification](sw_spec.md) · [Project plan](EAFlow_Project_Plan_G13_Phase1.md) · [Pilot data](#pilot-data)

![Dashboard of the MyEA prototype](docs/prototype-dashboard.png)

> **Project status: proposal and feasibility (1 January 2027).** The repository contains a design, a simulated prototype, pilot data and executable checks for the first staging contract. The production system has yet to be built. All numbers shown in the prototype are simulated.

## Overview

Before an organization changes a system, its architects need to know what that system supports, which data it uses and what depends on it. This information is spread across process documents, system registries and people. One system may appear under two names, and two different systems may share a similar name.

MyEA is designed to read these sources, propose a model of the current (As-Is) architecture, and show the evidence behind every proposal. An expert reviews each proposal before it enters the model.

**Research question.** When names are ambiguous, does adding approved relationships from the architecture graph reduce false merges, compared with text and vector search alone?

## How it works

```mermaid
flowchart LR
    A["Documents, tables,<br/>CMDB, OpenAPI, SQL"] --> B["LLM through MCP<br/>proposes elements<br/>and relationships"]
    B --> C["Staging area<br/>with evidence"]
    C --> D{"Expert<br/>review"}
    D -->|"needs evidence"| B
    D -->|"approved"| E[("Master model<br/>XML + Git")]
    E --> F["Five<br/>quality gates"]
    F --> G["Diagrams, XML,<br/>As-Is report"]
```

The LLM never writes to the master model directly. Every proposal carries its source location, and only an authorized reviewer can approve it.

![Review page with source evidence and proposed relationships](docs/prototype-review.png)

*Review page of the prototype. The interface is in English and the sample organization data is in Thai.*

## Phase 1 scope

| Module | Main capabilities |
|---|---|
| 1. Setup and ADM | Project scope, iterations, templates, roles and Baseline Plateau |
| 2. Data intake | Forms, PDF/DOCX, Excel/CSV, CMDB, OpenAPI and SQL |
| 3. AI analysis through MCP | Extraction, duplicate and conflict detection, follow-up questions |
| 4. Review and approval | Compare evidence, then edit, merge, split, reject or approve |
| 5. Model storage and validation | XML and Git, Appendix B rules, completeness checks, impact paths |
| 6. Views and export | Viewpoints, heatmaps, XML, TOGAF documents and As-Is report |

Target architecture and migration planning (Phase 2) and governance (Phase 3) are future work.

## First integration

Start with one registration manual and one system registry. A prepares a proposal, B checks IDs and relationships, and C presents the evidence and captures a decision. The [architecture](docs/architecture.md) explains the handoff and how the approved revision is published. The [evaluation protocol](docs/evaluation.md) defines the comparisons and separates pilot checks from the independent study.

Use the [synthetic Thai example](contracts/example.json) with the [ChangeSet schema](contracts/changeset.schema.json). Both sources use `R01` for different things. Preserve the two identities and trace the proposed Access relationship to its sources. The example is a draft for review.

### Run the checks

In a Python 3.14 virtual environment at the repository root, run

```bash
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m ruff format --check .
python -m unittest discover -s tests -v
```

[CI](.github/workflows/ci.yml) runs on pushes to `main` and PRs targeting it. PRs also check dependency changes. Follow the [issue and PR rules](AGENTS.md#pull-requests-and-human-approval). All code changes require a PR, passing checks and approval of the latest changes by at least one other human teammate. The tests cover the staging contract, the initial XML fixture, Canada ranking counts and two controlled graph tasks. They do not run the prototype or certify an Exchange format.

## Proposed technology

| Layer | Starting choice |
|---|---|
| Web | React, TypeScript, Cytoscape.js |
| API and background jobs | Python, FastAPI, Pydantic |
| Master model | XML and Git, lxml, versioned rule sets |
| Search and graph checks | SQLite FTS5, NumPy, scikit-learn, NetworkX |
| Local AI | Ollama with Qwen3, BGE-M3 embeddings, MCP over stdio |

These choices may change after the pilot. The reasons are in the [project plan](EAFlow_Project_Plan_G13_Phase1.md).

## Prototype

The prototype is a single HTML file and needs no installation. Its AI responses are simulated.

Use the screens as a workflow reference. The prototype can reuse relationship IDs after deletion, lose merge and lifecycle decisions on export, and highlight dependencies in both directions. Its conformance badge is simulated. See the [regression cases for implementation](docs/architecture.md#regression-cases).

```bash
git clone https://github.com/punkharb/MyEA-Capstone.git
```

1. Open `eaflow-prototype.html` in a browser.
2. Go to **Intake & MCP Synthesis** and click **Synthesize with MCP** on a sample document.
3. Go to **Review & Approve (HITL)** and approve or reject the proposal.
4. Go to **ArchiMate 4 XML & Export** to see the updated model.

## Feasibility results

These checks test the approach and the tools. They are not results of MyEA.

| Check | Result | Limit |
|---|---|---|
| [Match 195 descriptions to capability names](EAFlow_Advisor_Update_G13_Phase1.md) in the Government of Canada model | Best baseline (character TF-IDF): 44.1% correct at rank 1, 63.6% in the top 3 | One English model, no LLM |
| [Import and re-export a Thai sample in Archi](MyEA_Evaluation_Toolkit_Update_G13.md) | All 4 elements, 5 relationships and 22 properties preserved | ArchiMate 3.x exchange format, one sample |
| [Open the prototype's XML in Arkidor](EAFlow_Arkidor_Check_G13.md) | Rejected: the 4.0 namespace is not recognised | One file, one tool |

## Pilot data

| Package | Contents | Guide |
|---|---|---|
| [Evidence pack](EAFlow_Evidence_G13.zip) | 60 ambiguous pairs, 12 change cases, a fictional Thai registration case, blank forms | [Evidence guide](EAFlow_Evidence_G13.md) |
| [Research pack](EAFlow_Research_G13.zip) | Government of Canada model and baseline, Thai and VOA pilot cases | [Research guide](EAFlow_Research_G13.md) |

> **Warning:** each package contains both questions and answer keys. Do not give a whole ZIP file to a model. Keep the keys out of prompts and search indexes.

## Documentation

| Document | Purpose |
|---|---|
| [Project scope](EAFlow_Project_Scope_G13_Phase1.md) | Problem, modules and acceptance criteria |
| [Project plan](EAFlow_Project_Plan_G13_Phase1.md) | Research questions, architecture, evaluation and risks |
| [Milestones](EAFlow_Milestones_G13_Phase1.csv) | Dates, work split and evidence for each step |
| [Software specification v2.1](sw_spec.md) | Full design of the platform |
| [Advisor progress note](EAFlow_Advisor_Update_G13_Phase1.md) | Findings, baseline experiment and questions for the advisor |
| [Advisor reference update](MyEA_Advisor_Reference_Update_G13.md) | How the supplied standards affect the requirements |
| [Evaluation toolkit update](MyEA_Evaluation_Toolkit_Update_G13.md) | Archi test, scoring method and open decisions |
| [Early research notes](EAFlow_Research_Notes_G13.md) | First survey of datasets and pilot ideas |

Blank templates: [ideation](Project_Ideation_Template.md) · [scope](Project_Scope_Template.md) · [technical profile](Technical_Profile_Template.md)

## Roadmap

| Date | Milestone |
|---|---|
| 15 Jan 2027 | Project proposal |
| 1 Feb 2027 | Feasibility study presentation |
| 17–27 May 2027 | Design presentation |
| Aug–Dec 2027 | Implementation, evaluation and final demo (CSC499, dates to be announced) |

## Known limitations

- No official exchange schema for ArchiMate 4 has been found. The XML sample in the specification is not ready for exchange with other tools.
- The answer keys have not been approved by an independent expert.
- Local LLMs have not been tested yet.
- The case study, reviewers, exchange tool and some ArchiMate 3.2 to 4 mappings still need confirmation from the advisor.

## Repository notes

- **Names.** Files that start with `EAFlow_` keep the former project name so that links and test records stay valid.
- **Language.** Documents are in English. Thai is kept for test cases, expected answers and sample model data. The earlier Thai versions are at commit [`2efaf61`](https://github.com/punkharb/MyEA-Capstone/tree/2efaf61).
- **Standards.** TOGAF and ArchiMate are trademarks of The Open Group. Their documents are not included here and need separate usage rights, including for use with AI.
- **License.** No license has been chosen for this repository yet. Third-party data keeps its own license.
