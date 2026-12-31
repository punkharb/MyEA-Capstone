# MyEA — CSC498 project scope

**Group G13 • Team of 3 • Phase 1 proposal • 1 January 2027**

**Thai title** ระบบช่วยสร้างแบบจำลองสถาปัตยกรรมองค์กรปัจจุบันด้วยปัญญาประดิษฐ์ตามมาตรฐาน TOGAF 10 และ ArchiMate 4

**English title** MyEA — AI-Assisted Enterprise Architecture Baseline Modeling Using TOGAF 10 and ArchiMate 4

## 1. Problem, users and goal

When an organization is going to change a system, the architecture team must identify which work the existing system supports, what data it uses and which other systems it relates to. This information is often held in process documents, system registry tables and explanations from the system owners in each department. Different names may refer to the same system. Conversely, systems with similar names may do different work. Meetings help to resolve doubts, but the team still has to record evidence, check relationships across documents and review the impact when plans change.

**The main users** are enterprise architects, who must review and accept the model. Process owners, the data team, the application team and the infrastructure team check the evidence and confirm the facts in their areas of responsibility.

**The goal** is for users to be able to identify which systems currently support which work, which evidence this is based on, and who still needs to be asked before the model is certified.

## 2. Scope proposed for acceptance

Follow all 6 modules in Section 9.1 of the MyEA Software Design Specification v2.1. Use eaflow-prototype.html as the reference for the screens and the acceptance steps. The sample AI answers in the prototype are simulated data. The team will evaluate real data extraction separately.

| Software phase | Related TOGAF ADM phases | Required deliverables |
|---|---|---|
| 1 · Current architecture | Preliminary, A, the Baseline side of B–D, and Requirements Management | An As-Is model that has been validated and approved, with evidence and a quality report |

### Phase 1 — Build the current model

Support all 7 domains in the specification: Motivation, Strategy, Common, Business, Application, Technology (including Physical), and Implementation & Migration. Store the master model in XML files. It must be possible to rebuild the search index from these files.

| Module | Capabilities delivered |
|---|---|
| 1. Project setup and ADM steps | Partition the organization's scope. Define iterations and checklists. Select templates. Manage stakeholders, permissions and responsibilities. Set up profiles, specializations and the Baseline Plateau |
| 2. Data collection | Accept forms, PDF/DOCX documents, Excel/CSV tables, and data from CMDB, OpenAPI and SQL. Build Catalogs and Matrices. Provide tools to assess principles, readiness, risk and system interoperability |
| 3. Analysis with an LLM through MCP | Support the assistant in the web application and external clients. Provide Resources, Tools and 6 expert roles. Retrieve context by graph and by meaning. Extract elements and relationships. Propose duplicates, conflicts and follow-up questions |
| 4. Review and approval | Hold proposals in staging with the quoted text, document location and confidence level. Authorized users compare, edit, merge, split, reject or approve items before they are saved to the master model |
| 5. Model storage and validation | Manage XML and Git, with graph, text and vector indexes. Check types, relationships against Appendix B, allowed multiplicity, properties and completeness. Derive relationships and search for impact paths |
| 6. Display and export | Create viewpoints based on Appendix C, diagrams and Heatmaps. Export XML, the TOGAF document set and the As-Is report, with the validation status |

Screens and workflows must follow Parts 6–7 of the specification. This includes reviewing the steps in iterations, using architecture patterns and tracking requirements across phases. AI proposes changes only through the staging area. An authorized person must accept the work before the project's reference version is declared.

### Scope of analysis and future work

**First integration milestone.** Use a registration manual and a registry to demonstrate evidence intake, a staged proposal, a human decision, a versioned As-Is model and a checked export. Follow the [architecture and data contract](docs/architecture.md) and [evaluation protocol](docs/evaluation.md). This milestone exercises a subset of the six modules. The full Phase 1 acceptance criteria below still apply.

Phase 1 checks for missing data, capability and maturity levels that do not yet meet the criteria, and impact paths in the current model.

In line with Section 9.2, Phase 2 (To-Be, the comparison of As-Is with To-Be, and the migration plan) and Phase 3 (implementation governance and change tracking) are kept as future work outside the acceptance criteria.

## 3. Computer science work that the team develops and evaluates itself

1. **Matching data across documents.** Select pairs that are likely to match. Combine scores for name, meaning, type and neighbors in the graph. Set uncertain items aside for an expert to decide. Compare text and vector retrieval with and without approved one-hop graph context at comparable coverage. Include name-only matching and direct graph lookup as baselines where applicable.
2. **Checking graph consistency.** Turn rules into conditions that can be checked repeatedly. Separate errors against the standard from the project's own completeness rules. Report the incorrect items, the related paths and the evidence needed to correct them.
3. **Traceability.** Link each AI proposal to a document page or data row. Have the reviewer confirm it, or ask back when the evidence is not sufficient. Check impact paths in the approved graph.

## 4. Acceptance criteria and evaluation method

### Phase 1 criteria from Section 7.5 and Part 8 of the specification

- Check 100% of types, relationships, multiplicity and properties against the rules, with no critical errors. Compliance with the rules must still be evaluated separately from agreement with the facts in the documents.
- The target for cross-domain links is 90–95%, as stated in the specification. Agree on the actual cut-off value before testing, and record the reasons for exceptions.
- No conflict is left undecided, and no duplicate pair with a score above 0.85 is left unreviewed. All Tier 1–2 data (100%) and at least 85% of the whole model must have a source or a person who confirmed it. The templates enabled in the project are complete, and 100% of them can be exported.
- Test a model with at least 10,000 elements and 50,000 relationships. The targets are less than 200 milliseconds for a search through the index and less than 50 milliseconds per item for the Appendix B check. Record the machine, the query set, the number of runs and the 95th percentile time so that the test can be repeated.
- Test export and re-import through an agreed external tool. Check identifiers, types, relationships, profile properties and domain structure before and after. The Schema version and the supported tools must be confirmed before development.
- Test that read, propose and approve permissions are separated by domain. Keep a history that can be audited. Mask personal data and secrets before data is sent out. Support configuration of on-premise models and of cloud services that do not retain data, according to the data owner's requirements. Check the right to use the content of the standards before giving it to AI.

### Experiment

Separate the development set and the test set by case study. Have an expert check the answer key before the evaluation. Use the same source data to compare manual work, direct use of an LLM, and MyEA. Record the model version, the prompts and the total time including review and correction. Keep the raw results before human review separate from the results after approval.

| Question | Metrics |
|---|---|
| How accurately does it extract data and merge duplicate names? | Precision, Recall and F1, reported separately for elements, relationships and duplicate pairs |
| How closely do the impact paths match the current data? | Precision and Recall of the related items against the answer key, with cases of insufficient evidence reported separately |
| Does it reduce the workload? | Total time per case, number of items that need correction, and cost of model calls |

The numbers in this section are targets and proposed criteria. There are no real experimental results yet. Set the pass values for accuracy after the pilot experiment and before opening the test set.

## 5. Preparation plan for a team of 3

| Proposed main owner | What must be prepared before starting | Evidence of readiness |
|---|---|---|
| Person 1 · AI and data | Request permission to use case studies. Prepare documents with masked data. Define how the answer key is labelled. Select the LLM and set the experiment budget | Sample documents with an answer key for elements, relationships, duplicates and evidence |
| Person 2 · Model and graph | Check the XML version, Appendix B/C and the target tools | An As-Is model that can be exported and read back, with the results of the graph and path checks |
| Person 3 · System and user experience | Check the TOGAF 10 set and the templates received. Define user roles. Prepare the shared project, automated tests and review screens | A demonstration of importing data, checking evidence, approving, and opening a saved version |

**Shared work.** Define the formats of Element, Relationship, Evidence and ChangeSet. Link the requirements of all 6 modules to the people responsible and to test cases. Arrange a meeting with the answer key reviewers.

**Pilot experiment.** Use a registration system manual and a system registry with duplicate database names. Have the AI propose relationships with evidence. If the database cannot be identified, ask the system owner. Save only after the reviewer confirms. Check quality in all five dimensions, export the XML and the As-Is report, then re-import and compare with the original version.

## 6. References and matters to confirm

The team has received the standards documents and templates from the advisor. Have people check conformity with them, and keep a registry of the forms that the team designed itself. Separate access rights from the right to use the material with Local AI. An Exchange XSD for version 4 has not yet been confirmed. Import and export through the Archi program window (GUI) with Exchange 3.x passed a test with one sample file on 30 December 2026. This is not yet a result of the MyEA system. See the [test results](MyEA_Evaluation_Toolkit_Update_G13.md). The sample reports are used to study evaluation methods, and completeness of format is kept separate from factual accuracy. See the [details](MyEA_Advisor_Reference_Update_G13.md).

Add test cases where the same identifier has different meanings across documents and versions. Keep the source-local identifier separate from the canonical identifier. Have the AI propose a match, or ask back when there is not enough information, and have a person approve before merging.

- Section 7.5, Part 8 and Sections 9.1–9.2 of specification v2.1 are the basis for acceptance. The division of work and the experiment method are proposals from the team.
- The [case study in IEEE Xplore](https://ieeexplore.ieee.org/document/10900803/) is used to study how links in complex existing systems are identified.
- [Large Language Models for Generating ArchiMate Models](https://doi.org/10.1007/978-3-032-26363-6_2) and [its accompanying dataset](https://zenodo.org/records/18337616) are used when considering the early experiments. The model version and completeness must be checked before use.
- Confirm the following with the advisor: the case studies, reviewers, rights to use the data and standards, XML version, target tools, templates, cut-off value for links, and test machine.
