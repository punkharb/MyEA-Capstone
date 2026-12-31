# MyEA • Progress note for the advisor

G13 · 22 December 2026 · Discussion draft

MyEA — AI-Assisted Enterprise Architecture Baseline Modeling Using TOGAF 10 and ArchiMate 4

The team follows all 6 Phase 1 modules in Section 9.1 of the specification. They cover project setup, data intake, analysis through an LLM and MCP, review and approval, model validation, and finally creating diagrams and exporting XML and the As-Is report. The advisor's prototype is used as a guide for the screens. Phases 2–3 are future work. The system change cases below are used to show the problem of duplicate names.

## Update from the reference documents

The team chose the name MyEA and has received the TOGAF 10, Template Deliverables and ArchiMate 4 reference documents. They are used for human checks of the template registry and the rules. The right to use them with AI is kept separate from the right to access them. The sample documents help to define test cases for identifiers that repeat across documents and for fact checking. However, they have not yet been certified as Ground Truth or as experimental results of the system. See the [detailed note](MyEA_Advisor_Reference_Update_G13.md).

## Findings from a Thai organization

The [enterprise architecture of the Electronic Government Agency (EGA), Table 22, document page 58 / PDF 60](https://www.dga.or.th/wp-content/uploads/2015/08/file_4bd4ed97187349d235ecd5178e0e41c8.pdf#page=60) is a past plan. It is used to check whether an interpretation of the plan matches the document. This information does not confirm that the plan was implemented successfully.

| What was observed | What the document states | What should be checked in MyEA |
|---|---|---|
| Procurement Management has the same name in both versions | The plan is to develop a replacement system, because the existing package does not fully support PC-S02 work and cannot be modified | Keep the existing system and the replacement system as separate items, even though the name and the mission carry over |
| Contact Center and Problem Tracking | The target is for Contact Center to support the functions of both | Allow a function to be traced to more than one source system. Do not assume a system shutdown date |
| Change Management | Supports process PC-S10 | Cite evidence that links the system to the process. Check the identifier and the direction |

**Proposed experiment.** In the first round, show only the names and the current data, and measure abstention when the evidence is not sufficient. In the second round, open Table 22, then check the type of change and the location of the evidence. The second round measures document reading. It must not be counted as predicting the plan in advance. These three cases have not yet been tested with an LLM.

## What was actually tested

The test used the [GC Business Capability Model v2.0](https://github.com/canada-ca/architecture) from the EAFlow_Research_G13.zip set. From 197 entries, 195 pairs were selected, and 2 entries with identical descriptions were removed. The system had to rank the names that fit each description. XML identifiers were used to check the rank of the correct name, which is the answer key.

| Method | Correct at rank 1 | Correct in the top 3 | Correct at rank 1 after removing the 10 items that contain the full name |
|---|---:|---:|---:|
| Word-level Jaccard | 48/195 (24.6%) | 73/195 (37.4%) | 41/185 |
| Word-level TF-IDF | 48/195 (24.6%) | 86/195 (44.1%) | 41/185 |
| TF-IDF on groups of 3–5 characters | 86/195 (44.1%) | 124/195 (63.6%) | 78/185 |

Compared with Jaccard, the character-level method corrected 46 wrong items but missed 8 items that had been correct. The net gain is 38 items, or 19.5 percentage points. There are still 71 items where the correct answer is not in the top three. If only these three options are passed to the AI to choose from, with no further search allowed, it can answer at most 124 of the 195 items in this set correctly.

**Limits of the result.** This test matches descriptions to English names within a single model. The result cannot yet be used to confirm system matching across versions in Thai cases or the accuracy of an LLM.

**Steps to repeat the test.** Use labels.csv sorted by C identifier, and queries.csv, from the Canada folder. Calculate Jaccard from sets of lowercase words [a-z0-9]+. In scikit-learn 1.9.0, use TfidfVectorizer in word mode with the same word pattern, and in char_wb mode with the range 3–5. Keep the other default values. Learn the weights from the full set of names only. Transform the descriptions, then multiply the vectors, which are normalized to a length of one. Round TF-IDF scores to 12 decimal places. Sort the scores from high to low, and break ties by C identifier from low to high. The results were checked again for all 195 rows.

**Reading the results for each item.** In EAFlow_Baselines_G13.csv, the query column is the question identifier and key is the answer key. literal=1 means that the full name was found, ignoring upper and lower case. The jaccard, word and char columns give the rank of the correct answer, starting from 1. word_first and char_first are the identifiers of the answers ranked first.

## 5 more research papers read

1. [Shortcut or Understanding?](https://model-engineering.info/publications/papers/CAiSE26-CR-Web.pdf) §4.2 studies the prediction of element types from labels and graph structure. It suggests reporting results separately for full names, abbreviated names and duplicate names. This work does not directly measure the merging of duplicate systems.
2. [Supporting the Assessment of Software Modernisation Rules](https://model-engineering.info/publications/papers/PoEM2026-SoftwareModernization.pdf) §3–4 tests 11 sets of queries on 961 models. Not every model has complete property data, so missing evidence should be separated from rule violations.
3. [LLM support for enterprise modelling](https://link.springer.com/article/10.1007/s44163-026-01056-y) §6 uses the structure of the modelling language to help design prompts. It is suitable for comparing plain prompts with prompts that specify the output type.
4. [Large Language Models for Analyzing Enterprise Architecture Debt](https://ris.utwente.nl/ws/files/526877074/published.pdf) page 7 reports confusion between documents when they are sent together. Source identifiers and page numbers should be checked separately from the correctness of the content.
5. [Agentic Generative AI for Methodology-Grounded Modelling](https://www.mdpi.com/2078-2489/17/6/570) Tables 5 and A1 show that extracting interactions scored lower than identifying the actors involved. Element scores should therefore be separated from relationship scores. This work maps business ecosystems, so its scores cannot be compared directly with MyEA.

## Questions for the advisor

The team would like to test whether adding confirmed system relationships helps to reduce false merges of items with duplicate names and to identify impact better in the current model. The team asks for advice on case studies, reviewers and tools for testing XML re-import.
