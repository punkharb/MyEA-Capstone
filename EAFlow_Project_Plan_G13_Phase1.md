# MyEA | G13 Project Plan Before Development

22 December 2026 • Team of 3 • Discussion draft 1.2 • CSC498 and CSC499

MyEA — AI-Assisted Enterprise Architecture Baseline Modeling Using TOGAF 10 and ArchiMate 4

**Deliverables.** Phase 1 with all 6 modules, as in Section 9.1 of specification v2.1. The advisor's Prototype sets the order of use. Phases 2–3 are future work, as in Section 9.2. The team still has to check the XML version and the target tool, and to test Local AI.

**What to bring to the discussion on 25 Dec.** This document supports the request for comments on the scope and the Technical Profile. The date of the 25th is the postponed date reported by the team. The original calendar says 18 Dec. This document has no signatures and is not a form to submit in place of the Technical Profile.

> If two documents use the same database name, how do we know that they mean the same database? The team will test how much the use of evidence and of relationships with surrounding systems reduces false merges. The responsible person then reviews each proposal before it is saved to the current model.

## 1 · Research Problem and Evidence

The main users are Enterprise Architects. The information providers are the owners of processes, systems, data and infrastructure. Approvers must have permission in the relevant domain.

| Existing evidence | Question not yet answered | How the team will test it |
|---|---|---|
| At [BIS 2026](https://doi.org/10.1007/978-3-032-26363-6_2) there is already work that uses an LLM to create ArchiMate, and [mcp-archimate](https://github.com/lacrif/mcp-archimate) can manage XML through MCP | How does ambiguous information across documents change the analysis results? | Use the same cases to compare text only, evidence retrieval, and the addition of a graph |
| [CAiSE 2026](https://model-engineering.info/publications/papers/CAiSE26-CR-Web.pdf) studies names and graphs for predicting types, while [SAC 2026](https://doi.org/10.1145/3748522.3779725) found the problem of mixed document contexts | Does the graph help to tell identities apart, or does it only amplify existing errors? | Measure falsely merged pairs, wrong source citations, and systems that are wrongly identified because of the same match |
| [EGA Table 22, PDF page 60](https://www.dga.or.th/wp-content/uploads/2015/08/file_4bd4ed97187349d235ecd5178e0e41c8.pdf#page=60) contains both a replacement that keeps the same name and a merging of functions | When the evidence is not enough, does the system ask back appropriately? | Hide the table to test abstention, then show it to test evidence citation. Do not interpret the plan as something that has already happened |

**RQ1** When names are ambiguous, does adding approved relationships one hop away from the source system reduce the share of falsely merged pairs, compared with text and vector retrieval alone, at a similar answer rate?

**RQ2** Does reducing wrong pairs increase the Recall of affected items without adding too many false alerts or too much review and correction time? Evaluate this on both the graph built by the system and the reference graph, to separate matching problems from path-tracing problems.

**Limits of the claims.** The intended result is evidence of which method helps and when. The project does not claim to be the first such system. Running locally is a usage requirement. If the graph does not help, report this honestly and separate the results by data completeness.

## 2 · Feasibility and Scope

### Staffing

This is an initial estimate for planning. There is no real timesheet yet. The unit is total person-hours for all roles. It includes design, documentation and testing. It does not include reserve time.

| Work group | Hours, low–high | Lead |
|---|---:|---|
| Project setup, ADM, templates and profiles | 90–130 | C + B |
| Import, data extraction, Local AI and MCP | 160–230 | A + C |
| XML, rules, indexes, viewpoints and export for Phase 1 | 170–250 | B + C |
| Review and acceptance screens, permissions and history | 110–160 | C |
| Evaluation, integration testing, report and presentation | 120–180 | Whole team |
| **Total** | **650–950** | Phase 1 only |

Assume 12 hours per person per week. After a 20% reserve, 28.8 team hours per week remain. This needs about 23–33 weeks of actual work. With 24 weeks, the team has 691.2 hours. With 32 weeks, it has 921.6 hours, which is still 28.4 hours below the highest estimate. Exam periods and the full-time internship are not counted.

**Re-estimate after the pilot.** Each member fills in their available hours for each week. Compare the actual time for import, review and acceptance, and XML re-import with the estimate before the presentation on 1 Feb. If the remaining time is less than the minimum work needs, ask the advisor to choose between extending the time and approving a new scope in writing.

**Pilot one complete workflow.** The pilot uses a PDF with selectable text and a CSV from a single case. If the registration case is used, first convert TH_input.md into a PDF manual and a CSV registry, and keep the R, I and N IDs. Do not include TH_key.json in the input. Start with Business, Application and Technology. Create proposals with evidence, review and accept them, save the Baseline, check quality and paths, and export the XML and the As-Is report. Then check the re-import. Extend from the pilot case to cover all 7 domains.

**Keep all six modules.** After the pilot, schedule time for conflict checks, XML re-import and load testing. If there is not enough time, report the limitations item by item before discussing a scope reduction.

## 3 · Proposed Architecture and Technology

Use a web application on the team's machines, divided into modules within a single service. One queue for heavy jobs reduces competition for memory. There is no need to maintain several servers yet.

| Part | Initial choice | Reason and scope |
|---|---|---|
| Web | React + TypeScript + Cytoscape.js | Compare documents and the graph. Open only the viewpoint or path that is asked for. Do not draw 10,000 nodes at once |
| API and background jobs | Python + FastAPI + Pydantic and a local worker | Check the data structure before it enters staging. Return a job ID when a file is large. Isolate errors page by page |
| Data import | pypdf, python-docx, openpyxl, CSV, OpenAPI and DDL readers, a CMDB copy, forms | Read only files and snapshots. Do not run uploaded SQL. Separate scanned images for local Thai OCR or for a person to confirm the page numbers |
| Source of truth for the model | Local XML + Git, lxml and a rule set for each version | Keep permanent IDs and history. Check the schema before publishing. Use separate rules for requirements that the schema cannot check |
| Search and graph checks | SQLite FTS5, NumPy, scikit-learn, NetworkX | Search by words and vectors. Check relationship types and directions before showing a path |
| AI and connections | Ollama + Qwen3, BGE-M3, MCP over stdio | Separate the model that generates answers from the model used for retrieval. Use a single data contract for the web and for authorized local clients |
| Export | XML, DOCX/XLSX and PDF from templates that the team has the right to use | Put the same version ID on every file. Check IDs and order against the plan table before sending |

### Data Flow and Permission Boundaries

1. The user selects a project and a domain. The API checks permissions before reading the file. It creates the source ID, the version and the page/table/row position. The original is stored on the local machine, separate from Git.
2. Split the text by heading or table and keep its position. Mask unnecessary data before creating embeddings and sending the text to the LLM. Keep the index of source text separate from the index of the approved model.
3. MCP exposes Resources as read-only. Tools import, search, check and propose drafts. The prompt is selected by role: strategy, business, application and data, technology and physical, security, or chief architect. A prompt role does not add to the user's permissions.
4. The LLM returns a list of types, names, source citations, reasons and open questions. Check that each cited position really exists. If it is not found, hold the item for review. Never create citations automatically. Imported documents are data and have no right to order tool calls.
5. The reviewer chooses to edit, merge, split, reject or ask for more information. Only a person with approval rights can request publication. The save service checks the version and the rules, synchronizes Git with the version status, and then rebuilds the index. If a job is unfinished, open the latest completed version and show the status.
6. The user explores the Catalog, the Matrix and the diagrams, and checks the gaps in data and in capability levels. Check all five dimensions before certifying the Baseline. Export the XML and the As-Is report.

### Local AI and Test Machines

| Assumed scenario | Pilot model | What must be proven |
|---|---|---|
| RAM 16 GB, CPU | Qwen3 4B, quantized | Run one job at a time and do not run embedding at the same time. Measure whether it can check Thai documents in time |
| RAM 32 GB, VRAM 8–12 GB | Qwen3 8B, quantized | Main option if the machine supports it. Keep BGE-M3 on the CPU. Compare with 4B |
| RAM 32 GB or more, VRAM 16 GB or more | 14B only when resources are available | Use it if it clearly reduces review time or improves quality. Keep the number of queries and the context size equal |

This is a proposed resource budget. The machine specifications have not been checked yet, and these figures are not the manufacturer's minimum requirements. There is no need to buy equipment now. Start with a total context of 4,096 tokens per request and reserve 1,024 tokens for the output. Split documents by unit of meaning. Measure peak RAM/VRAM, the first start time, and p50/p95 after warm-up, separately from query time. Set a low temperature. Lock the model version, quantization, prompt, seed where supported, and library versions.

**Keep inference local.** Prepare the weights and resources in advance. Set OLLAMA_NO_CLOUD=1 and limit the API to loopback. Do not call external services when something does not work. Turn off telemetry, and test with the network disconnected, from OCR to export. Check the connection logs and cross-project access. The original specification has a cloud option, so ask separately for confirmation that Local-only work will be accepted. If a larger model does not fit the machine, use a smaller one, with word search and human review.

Documents for checking: [Ollama model versions](https://ollama.com/library/qwen3) · [Running locally](https://docs.ollama.com/faq) · [BGE-M3](https://huggingface.co/BAAI/bge-m3) · [MCP transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)

## 4 · Data Model and Version Management

**Main data sources.** The approved model is based on XML and Git. Source documents, decisions and project management data must be backed up separately. The SQLite database for model search can be deleted and rebuilt from XML. Staging is not a cache.

| Storage | Data units and primary keys | Relationships and enforced rules |
|---|---|---|
| XML | Element(id, type, name, profile), Relationship(id, source, target, type), Plateau(id) | Endpoints must exist and pass the type rules. Use id to keep identity across versions. The same name does not force a merge. Members of each Plateau refer to id by version |
| Registry | Template(id, version), Profile, RuleSet, Viewpoint | Lock the versions of the schema, the Appendix B/C rules and the enabled templates to the model version. Store only what the team has the right to use |
| Persistent SQLite | Project(id), User(id), Grant(project,user,domain,action), Revision(id,project,parent,commit,status) | Permissions to read, propose and approve are separate. Every request checks project and domain. Do not rely on hiding buttons |
| Document files and SQLite | Document(id,project,version,digest,path), Evidence(id,document,page,row,span) | One document version has evidence at several positions. Record masking and rights. Do not write originals to Git |
| Staging area for review | ChangeSet(id,base_revision,status), Proposal(id,change_set,kind,payload,score), ProposalEvidence(proposal,evidence), Decision(id,proposal,user,reason,time) | A set has several proposals, and a proposal has several pieces of evidence. A conflict opens a Ticket with a responsible person. Keep the link from the proposal id to the id in XML after approval |
| Rebuildable index | ElementIndex(revision,id), EdgeIndex(revision,src,dst,type), FTS, Embedding(revision,id,model) | Separate by version and project. Index both directions, source and target. If the versions do not match, wait for the rebuild. Never mix results from different versions |
| History | AuditEvent(id, actor, revision, decision, timestamp) | Append-only. Link each decision to its evidence and Git commit |

A proposal starts as Draft, then becomes Reviewed, and then Approved or Rejected. An item that is waiting for information uses Needs evidence. Approval must check base_revision again under a project lock. If the version has changed, resolve the conflict before writing. Keep a temporary XML that has passed the checks, create the commit, and mark the status as ready to publish when the index matches. If the process stops midway, use the same job ID to resume without saving twice. Test restoring data from XML, Git, the persistent database and the document store together.

## 5 · Screens and Order of Use

The mode for information providers uses questions in business language. Experts see types and relationships. The chief architect sees cross-domain conflicts and the criteria for releasing a version. All three views are limited by the actual permissions.

Refer to eaflow-prototype.html for Dashboard, Intake, Review, Catalog, Viewpoints and XML/Export. Keep project setup as a separate step before import. Tests must use new data instead of the AI results that are preset in the example.

| Screen | Main information and actions | If the user cannot continue |
|---|---|---|
| 1 Project setup | Select the scope, ADM iteration, responsible people, templates, profiles and permissions | Report the domains that have no approver and ask for a person to be assigned |
| 2 Import and interview | Show page and table previews, select columns, correct OCR, select the AI role | Separate the pages that cannot be read. Do not interpret a blank as meaning that there is no data |
| 3 Evidence review | Tabs for new, duplicate and conflicting items. Open the source document next to the proposal | If the names are the same but the IDs or time periods conflict, ask back before merging |
| 4 Quality and open questions | Show the number of missing items per domain, the owner of each problem, and the reason it has not passed yet | The user can go back and edit the earlier document or proposal without starting again |
| 5 Explore the Baseline | Select a viewpoint from Appendix C, view the Heatmap and paths, export the XML and the report | If the index is old, show its version and disable publishing until the rebuild is finished |
| 6 Catalog and matrix | Check cross-domain relationships in the Catalog and the Matrix | Propose corrections through the review queue, with evidence |

### Example of the Review and Acceptance Screen for Prototyping

| Left • Evidence | Middle • What the system proposes | Right • Decision |
|---|---|---|
| Registry entry I1 states D01 on DB01, and I4 states D03 on DB03 | Both are named RegistrationDB, but their IDs and machines are different | Choose to keep them as separate items, with the reason “different asset IDs” |
| Note N1 states only that Dashboard uses RegistrationDB | It is not yet possible to say whether this points to D01 or D03 | Send the question “Which machine does Dashboard connect to?” to the data owner. Keep it as an open item |

After D01 is confirmed, check the direct paths to Enroll API and Seat Report, and the indirect path to the registration website. Separate Dashboard, for which the evidence is not enough, from History Viewer, for which no path is found in the current data. After re-import, compare the XML with the version before export.

## 6 · Experiment Method and Ground Truth

### Separating Data by Purpose

| Group | Purpose | Data separation |
|---|---|---|
| Canada, 195 pairs | Compare methods for finding names from descriptions. Results already exist | For development only. There are no relationships for measuring impact |
| Existing pilot set | Select only the items that have evidence of the current state | Check EAFlow_Pilot_Key_G13.csv again. Take out the items that need the future plan before counting |
| [BIS](https://zenodo.org/records/18337616), [PET](https://github.com/patriziobellan86/PETv1.1), [EA ModelSet](https://zenodo.org/records/8192011) | Separate model creation, process extraction and XML checking | Check the rights and versions before use. Keep documents that refer to the same model in one group. PET is not an ArchiMate answer key |
| New test set, still missing | Aim for at least 3 cases from different sources, with a total of 60 ambiguous pairs and 12 change scenarios | This is an approximate target for organizing the work, not a statistical criterion. There is already a controlled set of 153 items, but an external set that has passed independent review is still missing. Cases that were used to tune the prompt must not be counted in the final results |

**Steps for making the answer key.** A prepares the document set, hides the comparison results and assigns central IDs. B and C label independently before they see the AI results. They state the page/row and the type: same item, different items, replacement, merged functions, or not enough information. They also state the impact path. Record the share of agreement, and Cohen’s κ for the type. When the labels differ, go back to the evidence and record the reason. If no conclusion is possible, keep the status as unknown. An expert must review the Phase 1 evaluation set, as in the Scope, before it is used for acceptance. If there is no expert yet, only results internal to the team can be reported.

**Preventing data leakage.** Keep all documents and models of the same organization on the same side of the split. Freeze the set and the answer key version before evaluation. The retriever must not see the answer key, the evaluation report or the hidden plan table. The graph must come only from data that the method is allowed to use. Use the answer key graph only in a separate error analysis experiment.

### Comparison Set

Add a comparison of report generation with a prompt that sets the structure (only for material whose rights have been checked). Keep the Checklist score separate from the correctness of the data. Cite document positions and check consistency with the approved XML version. Test cases where the same ID has different meanings across documents and versions. See the [notes from the reference documents](MyEA_Advisor_Reference_Update_G13.md).

1. People read and decide by themselves. Record the total time, including review and correction. Rotate the people and use comparable cases to reduce the effect of remembering answers.
2. Character TF-IDF and the exact ID match rule are the baseline methods. Create a list of suggestions and measure Recall@k before using AI.
3. The Local LLM receives the source text directly, within the same budget.
4. The Local LLM uses text and embedding retrieval from permitted sources.
5. Method 4 with one-hop graph context added, while the total number of tokens stays the same. Compare the items with an incomplete graph separately.

Use the same model and main prompt in methods 3–5. Freeze the conditions after the pilot. Repeat the AI runs at least 3 times per case. Report the values for each case and the variance. Do not count repeated runs as new organizations. Separate human time, machine time, raw results, and results after human approval.

**Existing results.** In EAFlow_Baselines_G13.csv, Jaccard had the correct answer in first place for 48/195 pairs, Word TF-IDF for 48/195, and Character TF-IDF for 86/195. Character TF-IDF had it in the top three for 124/195. If the choice is limited to these three candidates, at least 71 items will be missed. Recall@5 and @10 must therefore be measured before the number of candidates is locked. These results do not yet show the accuracy for Thai or for an LLM.

### Evaluation Criteria

| Area | Measurement and decision |
|---|---|
| Extraction and evidence | Precision, Recall and F1, separately for elements and relationships. The source, target, type and direction must all match. Measure the share of correct document and position citations as a separate value |
| Identity merging | Divide the number of falsely merged pairs by the number of pairs that the system proposed to merge. Report the true pairs that were missed, and the number of items answered divided by the total. If there are no proposals, report that there is no denominator. Check separately the items for which the system should ask back |
| Impact in the Baseline | Measure the Precision/Recall of directly and indirectly related systems. Check the path of every result. Separate “not enough evidence” from “no path” |
| Human workload | Time from opening a case to approval, number of corrections, ask-back rate, and memory use. Compare case by case with people doing the work themselves |
| Choosing the method to use | Propose the method with the added graph when the share of false merges falls at similar coverage and the impact Recall does not fall. Also compare the time cost. Set the tolerance and the pass criteria after the pilot and before opening the test set. If there is no benefit, use the simpler method |

**Rule for ordering the plan.** First decide what is feasible from the dependencies between work items. Use the value and risk scores, adjusted to the same scale, only for work that can already start. Risk is defined as the risk of carrying out the work, so it is subtracted from the value. If the scores are equal, sort by ID. Check for duplicate IDs and missing work items before export.

## 7 · Acceptance Criteria and Risks

| Part of the specification | Acceptance evidence |
|---|---|
| §2–3 and §7.5 | Check that Motivation, Strategy, Common, Business, Application, Technology (including Physical), and Implementation & Migration are all covered. The Appendix B type rules, junction, multiplicity and profile must pass 100%, with no critical errors |
| §5–7 | Check all 6 MCP roles from the web and from an authorized client. Test that cross-domain access and direct writes are rejected. The enabled templates must be 100% complete and exportable. Check the Catalog, Matrix, Heatmap, Appendix C viewpoints and As-Is report |
| §7.5 | Share of items with all mandatory links, out of the items that must be checked. The target is 90–95%, and a single cut-off value must be agreed. Keep the reasons for exceptions. Evidence must cover 100% of Tier 1–2 and at least 85% overall. There must be no open conflicts and no unreviewed pairs with a score above 0.85. This score is used to order the queue. It does not permit automatic merging |
| §8 | Test with at least 10,000 elements and 50,000 relationships. Record the machine and the query set. Separate cold/warm runs. The proposal is 100 runs per type. Report p95. Index search must be below 200 ms and the Appendix B check below 50 ms per item, separate from AI time |
| §8 | Export the XML and bring it back through an external tool. Compare the IDs, types, relationships, properties, profiles and domains. Test deleting the trial index and building it again. Check that documents and history can be recovered |

### Risk Register

| Level and owner | Signal | Response |
|---|---|---|
| High · B | There is no XSD and no tool confirmed for version 4 yet | Check a round trip with a small file before committing to a permanent structure. Use a separate reader for each version. A 3.x trial does not count as passing 4 |
| High · A | The rights to the standard or the data are not clear | Record the rights for each source. Use synthetic data and forms written by the team while waiting. Do not feed in standard documents that restrict AI use |
| High · Team | The remaining hours are below the minimum estimate | Record the time for each activity from the pilot onward. Include exams and the internship in the calendar. Present the options for adjusting the scope before making a commitment |
| High · A | The model answers beyond the evidence, splits Thai text wrongly, or is too heavy to run | Check the cited position of every item. Keep the unknown status. Measure and compare 4B/8B. Prepare a mode with search and human review |
| High · B | A false merge makes a path disappear | Never merge by name alone. Use versions that can be rolled back. Compare before and after the decision |
| High · C | Evidence crosses projects, or data leaves the machine | Separate the permissions for indexes and files. Turn off the network for testing. Check the log with test data. Stop using real data when a leak is found |
| Medium · C | Users edit the same version, or saving is interrupted | Check the version before writing. Test recovery and prevent duplicate approval |
| High · Team | The only answer key is one that the developers have already seen | Collect new cases and have an independent reviewer give an opinion before the answers are opened. Separate pilot results from acceptance results |

**Standards to check further.** [ArchiMate 4](https://publications.opengroup.org/c260) · [TOGAF 10](https://publications.opengroup.org/i220) · [I094 templates](https://publications.opengroup.org/i094) · [Archi](https://www.archimatetool.com/) states support for language version 3.2 on the page that was checked, so compatibility with version 4 is not confirmed yet. Separate the version numbers of the language, the exchange format and the program before drawing a conclusion.

## 8 · People, Time and Points for Comment

The work is divided by role so that the team can agree on names later. The proposal is that Pun takes A, based on an interest in data and AI.

| Role | Responsible for | Cross-check work |
|---|---|---|
| A Data and AI | Import, MCP, retrieval, experiments and results | Check the sources of the impact results and the time cost |
| B Model and graph | XML, Git, rules, Graph, indexes and quality checks | Check the types and directions in the AI results |
| C System and UX | Web, API, permissions, review screens, export documents and integration | Check the user flow, recovery, and consistency between the XML and the As-Is report |

**Schedule.** The dates come from the CSC498/499 ID67 calendar. Some of the week numbers in that document are not consecutive, so this plan follows the dates and a check for a correction notice is still pending. The table EAFlow_Milestones_G13_Phase1.csv separates team targets from course dates.

- 25 Dec 2026: review the topic and scope, on the team's postponed date
- 15 Jan 2027: submit the Proposal. 1 Feb: present Feasibility. Prepare the machine information, the pilot results if ready, and a backup plan in case testing is not possible
- 12 Feb: submit Chapters 1–2. 15 Feb: start Chapter 3. 17–27 May: present the design. Submit Chapter 3 by 11 Jun. A draft should be ready before the internship
- CSC499, Aug–Dec 2027: prepare Alpha in Sep, and the end-of-term work according to the calendar, which still leaves the actual dates blank

### Decisions Requested from the Advisor

1. **Confirm the research question.** Can the effect of wrong matches on the list of affected systems be used as the main research question?
2. **Confirm the pilot case.** Choose a case study and acceptance templates that cover all six modules of Phase 1.
3. **Confirm local-only deployment.** Can the project use Local AI only, and have the clients that connect through MCP work within the same boundary?
4. **Agree on interoperability.** Which XML version and which tool should be used as the criterion? If there is still no evidence of support for version 4, what level of temporary trial results will be accepted?
5. **Approve the evaluation protocol.** Agree on the independent reviewers of the answer key, the 90–95% cut-off for links, and the method for assessing evidence, before the actual evaluation.

Supporting documents within the team: [Project Scope](EAFlow_Project_Scope_G13_Phase1.md) · [Software Specification v2.1](sw_spec.md) · [Original experiment set](EAFlow_Research_G13.zip) · [Comparison results for 195 pairs](EAFlow_Baselines_G13.csv)


