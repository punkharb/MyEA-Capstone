# MyEA G13 | Answer key set and status of the standards

31 December 2026 • For planning before development • No Local AI test results yet

## What is ready to use

This dataset is used to test matching and impact-tracing logic with controlled variables. The system structures come from public files. The fictional names, the pairing of candidates and the change events were created for the experiment. There is no claim that these are incidents that really happened or an answer key from an organization.

| Task | File with the same name in Input and Keys | Size and how to measure |
|---|---|---|
| Resolve ambiguous names | ambiguous.csv | 60 questions. Expected answers: same 24, different 24, ask 12. Measure macro-F1 over all three classes, together with the number of false merges and the number of times the system asks back. |
| Impact analysis | changes.csv | 12 cases. One provider changes in each case. Check the set of direct impacts, the set of indirect impacts, and the paths. There are 31 example paths in total. In 2 cases no dependent is found in the graph. |
| Check lookup by ID or name | pairs.csv | 60 extra questions. They check exact matching and partial text matching. Do not use the accuracy on this set to make claims about AI results, because the asterisk reveals the ask class. |
| Check work from the previous round | Keys/pilot_21.csv | 15 questions from the simulated registration case and 6 reference answers from documents. The sources have been rechecked by AI. No expert has signed off yet. |

**How to use** Always keep Keys out of the model's search space. Do not feed in the whole ZIP. Do not embed the answer keys in the vector index. Use Input/registry.csv and Input/edges.csv as the shared data. Select the question file for one task at a time, and use id to match the results after processing has finished. The fictional registration set uses TH_input.md and TH_key.json. VOA uses VOA_input.csv and the answer key in pilot_21.csv. For the Electronic Government Agency (EGA), see the original page cited below.

### How to read the duplicate name questions

Each row is an independent situation. The two candidates A and B have the same display name in the same project. The question is whether the item found is A, given its relationship with the neighbor stated in the row.

- uses means that the item being identified is the consumer and the neighbor is the provider. used_by is the opposite direction.
- If only A matches, answer same. If only B matches, answer different. If both match, answer ask and state what extra information is needed, such as a service ID, a project name or another reference source. Do not guess.
- Example: VX2 has the candidates worker and db. The system being identified is used by result. Graph V has result → db, so the system is B and the answer is different.
- All 60 questions have been checked. None are duplicates when A/B are swapped, and all of them match the relationships in the graph. Case G has 21 questions, V has 19 and S has 20.
- Because the answer key was generated from the graph, always compare against a direct rule-based lookup of the connections. By definition, this rule gets every answer right. Beating a text-input method that cannot see the graph does not confirm that an LLM is more capable than the rule. If extraction is being evaluated, let every method see the same raw evidence and keep the answer-key graph separate.

### How to check impacts

Read the consumer → provider edges backwards from the provider that changes. A shortest distance of 1 edge is the direct group. A shortest distance of 2 or more edges is the indirect group. Do not count the starting point again. If both a direct and an indirect path exist, classify the item as direct. Keep one checkable path per item, and also accept other correct paths. NONE means that nothing was found within the scope of the data. It does not confirm that there is really no impact. Report empty cases separately when there is no denominator.

| Project | Source and rule for building the graph |
|---|---|
| G | [Online Boutique](https://github.com/GoogleCloudPlatform/microservices-demo/blob/main/release/kubernetes-manifests.yaml) Uses the targets named in environment variables where the services on both sides are in the file. Duplicate loadgenerator edges are merged. shoppingassistantservice is excluded because no deployment for it is found in this set. This gives 16 edges. |
| V | [Voting App](https://github.com/dockersamples/example-voting-app/blob/main/docker-compose.yml) Counts depends_on, including the seed profile. This gives 5 edges. |
| S | [Apache Superset](https://github.com/apache/superset/blob/master/docker-compose-non-dev.yml) Counts depends_on, including the websocket profile. This gives 6 edges. |

In total there are 25 services in 3 projects and 27 edges. Always keep the project IDs separate, even when names such as db or redis are the same. Compose relationships are requirements for starting services, not evidence of calls at run time. Do not combine results of different types into one number without a breakdown by project. The file Sources.csv gives the blob SHA for checking versions. Line numbers start at 1. The reference columns are identifiers taken from the image names, target variables, container names, ports or paths actually found in each project.

### Pilot answer key and reviewers

- [EGA Table 22](https://www.dga.or.th/wp-content/uploads/2015/08/file_4bd4ed97187349d235ecd5178e0e41c8.pdf#page=60) The page reference has been corrected to document page 59, PDF page 60. The procurement system is replaced but keeps the same name, the functions of Contact Center and Problem Tracking are combined, and Change Management is linked to PC-S10.
- [VOA pages 14–16](https://www.govinfo.gov/content/pkg/GOVPUB-B-PURL-LPS108175/pdf/GOVPUB-B-PURL-LPS108175.pdf#page=14) Check only the intent of the HR, finance and payroll plans. Do not infer that they were completed.
- The registration case has 7 tasks and 8 constraints. All 5,040 orders were checked and 6 orders pass: A B, followed by C D E in any order, then F G. Adding the rule that F must come before A creates a cycle.
- Use Forms/reviewer.csv to have two people label the items themselves before seeing the answer key. Record the disagreements and the reasons, then have an expert review Phase 2. The numbers above are not yet an independent evaluation. Do not claim this as the final test set if it has already been used to tune the method. Split by project. Do not randomly split rows that use the same graph. Do not use pairs and ambiguous as separate train/test sets when they refer to the same systems.

## Status of ArchiMate and TOGAF

See the [reference review note, 22 Dec](https://github.com/punkharb/MyEA-Capstone/blob/main/MyEA_Advisor_Reference_Update_G13.md). Add test cases for local IDs that repeat across documents, using data newly created by the team itself. The sample reports and the Checklist do not count as an independent answer key or as MyEA test results. The original controlled set stays at 153 items.

| Item | What can be confirmed | What is still missing |
|---|---|---|
| [ArchiMate 4 member edition C260](https://publications.opengroup.org/c260) and [non-member route I260](https://publications.opengroup.org/i260) | The official pages were found. There are terms that must be read and a sign-in is needed to get the files. | The reference documents have been received from the advisor, but the terms of the usage rights for the team and for AI are not yet confirmed. |
| XML Exchange | [Archi's schema example](https://github.com/archimatetool/archi/tree/master/org.opengroup.archimate.xmlexchange/xsd) states Exchange 3.1. Keep the language version and the file version separate. | No official XSD confirmed to fully support language version 4 has been found yet. Opening a file again in the Archi program window (GUI) has passed with one sample file in Exchange 3.x format ([test result, 30 Dec](https://github.com/punkharb/MyEA-Capstone/blob/main/MyEA_Evaluation_Toolkit_Update_G13.md)). It has not been tested with files from the MyEA system. Changing the file extension is not certification. |
| [TOGAF 10 I220](https://publications.opengroup.org/i220) | There is a 90-day evaluation route and an Academic License, under the licensor's terms. | The TOGAF 10 documents have been received from the advisor. The team's usage rights are not yet confirmed. |
| [TOGAF 10 Template Deliverables I094](https://publications.opengroup.org/more-categories/templates/i094) | The official page lists Word files in a ZIP and shows Login to Download. | The template set has been received from the advisor. It is not published in the repository, and the rights for AI use still have to be checked. |

**Restrictions for Local AI** Read the actual terms of the license version before use, especially C260, I260 and I094, which have restrictions on Generative AI. Keeping the files on a local machine does not remove the restrictions. Do not put these documents into a prompt, RAG, an LLM embedding pipeline or a training set unless there is clear permission. Keep the reference library for people separate from the system's data store.

**What the team can use right away** Forms/index.csv lists F01–F14 by the deliverable names in sw_spec.md §3.1, and F15–F16 for the Roadmap and the Migration Plan. All the blank CSV forms were newly designed for collecting project data. They are not Word files from The Open Group and have not had an official conformance check. Forms/exchange_checks.csv has 10 items waiting to be tested. None are marked as passed in advance.

**Confirm the exchange target.** Before acceptance, record the language, the file format version, the source of the XSD, the target tool, and the differences before/after re-import. If the version 4 criteria are not available yet, keep the 3.x experiment results separate, and ask for approval before changing the criteria in the original spec.

