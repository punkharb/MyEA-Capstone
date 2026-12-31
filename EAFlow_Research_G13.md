# EAFlow • G13 starter set for experiments

19 December 2026 · Research document supporting the software Scope v2.1 · Proposed experiments; the delivery criteria have not been changed yet

## Ready to start today

| Question | Shown to the system | Kept for checking | What to measure |
|---|---|---|---|
| Which capability does a description match? | Canada/queries.csv and labels.csv | answer_key.csv | Top-1 and Top-3 |
| Should duplicate names across documents be merged, or should the system ask for more information? | Pilot/TH_input.md | TH_key.json | Correct pairs, wrong pairs, abstentions and evidence |
| Who is affected when a system is moved? | The same set of fictional Thai documents | direct, indirect, no_known_path in the answer key | Correctness and the paths cited |
| Can the ordered tasks actually be carried out? | Constraints in the fictional Thai case | precedence and cycle_example | Whether all tasks are present, how many ordering constraints are broken, and whether cycles are detected |
| Does the proposed plan cover the agency's direction? | Pilot/VOA_input.csv | VOA_reference.csv and pages 14–16 of the original document | Check each point: supported, conflicting, or no evidence |

**Caution** Do not give the whole ZIP to the model during evaluation, because the set contains both the questions and the answer keys. Always separate the permitted files first, following the table. This set is for development and error checking. Final results should be reported on new cases that have never been used to tune the method.

## 1 · Actual experiment results on the Canadian data

[Government of Canada Architecture](https://github.com/canada-ca/architecture) The file GC BCM 2.0 All Modeled Archimate Exchange Format.xml has 197 Capability elements and 1 Diagram. It has no relationship tags, so it can be used to check file reading and description matching, but it is not suitable for measuring impact path finding. The model is data published in the past. See the MIT License in Canada/LICENSE.txt

- GC_BCM_2.xml and inventory.csv hold the source file and the table of 197 extracted items.
- 3.2 Performance Management and 3.2.2 Performance Measurement were removed from the test questions because their descriptions are identical. They are kept in inventory to demonstrate a case where the system should ask back.
- Heading numbers were removed from the names, the items were put in separate orders, and Q and C IDs were created as two different sets. The original XML IDs were then used as the answer key. All 195 pairs were traced back and checked. In 10 questions the description already contains the full name, so some questions are easier than matching real documents.
- baseline.csv was produced by converting text to lowercase, splitting words with [a-z0-9]+ and using sets of unique words. The Jaccard score is the number of shared words divided by the number of all words in the union. Scores are sorted from high to low. Ties are sorted by C ID from low to high.

| Ranking result | Count | Percent |
|---|---:|---:|
| Correct in first place | 48/195 | 24.62 |
| Correct within the top three | 73/195 | 37.44 |
| Several answers tied for the highest score | 65/195 | 33.33 |

These are the results of a simple word-matching method on data from a single model. No LLM has been called yet, and the results cannot yet measure the merging of names across real documents. The proposal is to try TF-IDF and embeddings on the same set first, and then compare both the accuracy and the review and correction time. Look separately at the questions where the full name appears and the questions with tied scores.

## 2 · Real organization cases

### Marketing Organization, Ministry of Interior • Thai language

[EA plan, 2026 revision](https://market-organization.or.th/files/market/EA2569.pdf) has 117 pages. It is suitable as the main case for Thai-language documents. Use the PDF page numbers as in the links.

- [Page 108, Figure 2-6](https://market-organization.or.th/files/market/EA2569.pdf#page=108) A current-state (As-Is) diagram of the work of distributing fresh food to the corrections service. It shows general work-support tools connected to several groups of activities.
- [Page 111, Figure 3-4](https://market-organization.or.th/files/market/EA2569.pdf#page=111) The target (To-Be) figure shows a trading management system and a reporting system in the overview. This was read directly from the diagram. The two figures have different scopes, so do not conclude that an existing tool was retired only because it is missing from the figure.
- [Pages 94–96](https://market-organization.or.th/files/market/EA2569.pdf#page=94) Section 1.15 and the table of organization-level projects. Use them to check project proposals against years and budgets. This plan covers several missions, so do not force every project to link to the fresh food case.
- Pilot work: have two people independently transcribe the system names, the work each system supports and the figure numbers. Assign the status “evidence found / conflicting / unknown”. Agree on the result before opening the AI output. If only text input is supported, use the same table transcribed from the figures for every method, and report that people transcribed the figures.

### BBG / Voice of America • English language

[2009 plan, pages 14–16](https://www.govinfo.gov/content/pkg/GOVPUB-B-PURL-LPS108175/pdf/GOVPUB-B-PURL-LPS108175.pdf#page=14) Newly summarized as a CSV covering three areas: HR, finance and payroll. The payroll case has a plan to study system integration in FY2009 Q2 and a target of FY2010 Q2. The text in the document is a past plan and does not confirm that the work was completed. The related-systems field does not state what must always be finished first. Use the fictional constraints in TH_key.json when the task order needs a definite right-or-wrong check.

## 3 · Datasets worth building on

| Source | What can be checked | Use with EAFlow |
|---|---|---|
| [BIS 2026](https://zenodo.org/records/18337616) | The publication page lists a 3 MB ZIP under CC BY 4.0, with prompts, reference models, generated outputs and evaluation results. The ZIP has not been unpacked yet. | First choice for Text → ArchiMate. Keep Controlled and Organized in the same split because they refer to the same models. |
| [EA ModelSet](https://zenodo.org/records/8192011) · [structure](https://github.com/me-big-tuwien-ac-at/EAModelSet) | The record lists 863 models, 67.5 MB, with XML, JSON, CSV and Archi formats. The full repository has not been downloaded yet. | Test import, export and index rebuilding. Select by the usage rights of each model and split by source. The number of models does not guarantee that any single model is as large as 10,000 nodes. |
| [PET v1.1](https://github.com/patriziobellan86/PETv1.1) · [data page](https://huggingface.co/datasets/patriziobellan/PET) | The actual JSON/JSONL files were opened and counted: 45 documents, 417 sentence records and 1,832 relationships. See References/PET_counts.csv | Practice checking actors, activities, order and evidence positions. This is process data, not a direct ArchiMate answer key. |
| [PET baselines](https://github.com/patriziobellan86/PETbaselines) · [Knowledge Graph example](https://github.com/patriziobellan86/Process-Knowledge-Extraction-and-Knowledge-Graph-Construction-Through-Prompting) | Same family as PET | Study the comparison methods. Do not count them as additional independent cases. |
| [ArchiSurance XML](https://github.com/jwvveen/archimate-4.0/blob/main/archisurance-3.2.xml) | The actual tags were checked: 122 elements and 178 relationships. Both ends of every relationship refer to IDs that were found. | Suitable for checking connections after re-import. It does not prove that the file passes XSD 4. |
| [ArchiSurance Practice](https://github.com/yasenstar/ArchiSurance_Practice/blob/main/ArchiSurance_Practice.archimate.bak) · [original case](https://github.com/archimate-models/archisurance) | The Archi backup file was opened. It has 5 Plateau and 6 WorkPackage elements. | Try the intermediate plans A/B/C. Check direction from the actual relationships. Do not guess from the names that A must come before B. Fictional cases from the same family must stay on the same side when the set is split. |
| [GC Service Inventory](https://open.canada.ca/data/en/dataset/3ac0d080-6149-499a-8b06-7ce5f00ec56c) | A source to explore further for service.csv and service-std.csv. The files have not been checked yet. | Check the years, agencies and duplicate IDs before hiding the Service ID to try one-to-many matching. It is not yet confirmed that this data can be linked to the BCM. |

The only external file attached directly is the Canadian model, with its license. The rest are given as links, statistical derivatives or newly written summaries. Check the usage rights of each source before redistributing data or sending it to an external service.

## 4 · Research papers for writing Related Work

| Paper | Point to use |
|---|---|
| [Large Language Models for Generating ArchiMate Models (2026)](https://doi.org/10.1007/978-3-032-26363-6_2) | Combining several layers is a hard problem. Measure cross-layer relationships separately from finding names. |
| [Evaluating the Similarity of Enterprise Architecture Models (2019)](https://doi.org/10.1007/978-3-030-21290-2_35) | Compare methods for detecting similar elements. Also evaluate cases where the data is incomplete. |
| [The extended EA ModelSet (2025)](https://doi.org/10.1007/s10270-025-01278-1) | Select by source, language and usage rights. Check for duplicate models before splitting the set. |
| [Ontology-Based Validation of Enterprise Architecture Principles (2026)](https://www.mdpi.com/2076-3417/16/7/3352) | Compare rule-based checking and the explanation of errors. |
| [Architecture-Based Change Impact Analysis (2017)](https://doi.org/10.1109/ICSA.2017.17) | Separate finding the affected systems from over-reporting. |
| [Enterprise Architecture Migration Planning Using the Matrix of Change (2014)](https://doi.org/10.1016/j.procs.2014.05.264) | Consider the shared constraints between the existing systems and the target. |
| [Enterprise Modeling in Support of SOA Migration Analysis](https://doi.org/10.18417/emisa.13.1) | Compare migration options when more than one plan is possible. |

## 5 · Standards and comparable tools

- [ArchiMate 4](https://publications.opengroup.org/c260) The published terms restrict the use of the content with Generative AI. Check the usage rights that actually apply before putting the standard into a model. Use separately authorized sample data.
- [TOGAF 10](https://publications.opengroup.org/i220) has separate routes for personal evaluation and for the Academic License. The [official guidance](https://help.opengroup.org/hc/en-us/articles/21726647171730-Are-There-Any-Template-Deliverables-for-the-TOGAF-Standard) lists the version 10 templates as [I094](https://publications.opengroup.org/i094). The template set has not been downloaded yet.
- [Archi](https://www.archimatetool.com/) states language version 3.2 · [XSD example from Archi](https://github.com/archimatetool/archi/blob/master/org.opengroup.archimate.xmlexchange/xsd/archimate3_Diagram.xsd) · [mcp-archimate](https://github.com/lacrif/mcp-archimate) already has MCP/REST and Exchange 3.1. The XSD set and external tools that support version 4 as required by the spec are not yet confirmed. Record the language version, exchange version and tool version separately.

## 6 · Proposal for a three-person team

**Test the downstream cost of false merges.** The main question is: when system names are ambiguous, how much can adding graph context and allowing the system to ask back reduce the number of systems wrongly reported as affected, without adding so much review time that it outweighs the benefit?

1. The member in charge of data builds the answer key from the evidence before seeing the model's answers, and has a teammate check it again. Keep the disagreements and record the reasons. Mark points that cannot be interpreted as “unknown”, separate from wrong answers.
2. The member in charge of the model checks the XML round trip and the graph on ArchiSurance. Keep the differences in ID, type and direction. Use the fictional Thai case to test plans that have several orders and plans that have cycles.
3. The member in charge of the system builds the page for reviewing proposals together with their evidence. Measure the time from opening the document to approval. Compare manual work, direct LLM use, and an LLM with the graph. Measure results before and after human correction separately.

Record Precision/Recall/F1 for duplicate pairs and impacts, together with the abstention rate and total time. Do not remove the questions the system did not answer, because that would make the scores look higher than they really are. If only the team does the checking, report it as an internal evaluation. Do not claim that it is an endorsement by an organization.
