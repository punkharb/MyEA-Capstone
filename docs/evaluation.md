# Phase 1 evaluation protocol

**Team proposal for review.** The [scope, §4](../EAFlow_Project_Scope_G13_Phase1.md) governs acceptance. This protocol specifies how to test the research questions in the [project plan, §6](../EAFlow_Project_Plan_G13_Phase1.md).

## What does the graph add?

Test two methods on each case. The first retrieves text and vectors. The second adds approved one-hop relationships available **before** the decision. Hold the source revisions, candidate pairs, model, main prompt, total token budget and review instructions constant. Exclude the decision being predicted and any later corrections from both inputs. Record incomplete neighborhoods separately.

Compare raw predictions first, then report results after expert review separately. Repeat each model condition at least three times per case. Report paired differences by case and variation across runs. Count each organization once. Include manual review, exact ID matching, character TF-IDF and direct model input as additional comparisons. Record candidate Recall@5 and Recall@10 before choosing a shortlist.

## Controlled checks before the study

Use the [evidence pack](../EAFlow_Evidence_G13.zip) and its [guide](../EAFlow_Evidence_G13.md). Read only the relevant question file, registry and edges from `Input/`. Run each project separately. Save predictions by question ID before joining them with `Keys/` for scoring.

| Task | Deterministic baseline | Check |
|---|---|---|
| 60 ambiguous pairs | For `uses`, check candidate → neighbor. For `used_by`, check neighbor → candidate. A alone gives `same`, B alone gives `different`, both give `ask`. Flag missing matches for inspection. | Compare every label. The expected counts are 24 same, 24 different and 12 ask. The graph generated these labels, so this tests the lookup logic. |
| 12 provider changes | Follow consumer → provider edges backwards from the changed provider. Exclude the start. Shortest distance 1 means direct, 2 or more means indirect. | Compare both sets and validate a path per result. Accept alternative valid paths. Include both empty cases. In CH8, changing `result` has no dependents in the recorded graph. |

Keep these checks, the remaining controlled tasks, Canada retrieval pairs and Rostock pilot cases outside the independent test set.

## Independent study

1. A records permissions and versions. Keep each organization, related models and document revisions in one split. The planning target is at least three independent cases totaling 60 ambiguous pairs and 12 changes. This holdout is still pending.
2. B and C label independently before seeing predictions. Record evidence locations, paths and disagreements. Measure agreement and Cohen’s κ. Have an expert adjudicate. Keep unresolved labels separate from cases where the evidence warrants asking for clarification.
3. Freeze the split, label definitions, keys, settings, thresholds and scoring rules before opening the holdout. Keep keys and reports out of retrieval. Use the reference graph only for separate path diagnostics.

## Score and decide

| Measure | Calculation |
|---|---|
| False merge share | Incorrect `same` predictions divided by all `same` predictions. A merge when the key says `ask` is unsupported and counts as incorrect. |
| Coverage | Predictions of `same` or `different` divided by all scored pairs. Report `ask` as a third class in macro-F1 and count missing outputs separately. |
| Extraction and impact | Report precision, recall and F1 separately for typed elements, directed typed relationships and duplicate pairs. Score direct and indirect impact sets separately. Distinguish insufficient evidence from no path. |
| Review effort | Record citation accuracy, corrections, reviewer time, machine time, total time to approval and model cost per case. Score report completeness separately from factual accuracy. |

For each class or set, precision = TP / (TP + FP), recall = TP / (TP + FN) and F1 = 2TP / (2TP + FP + FN). Macro-F1 averages the three class scores equally. Report zero denominators as undefined, with counts. Prefer graph context only if false merge share falls at comparable coverage, impact recall holds and the review cost is acceptable.

**Pending agreement before evaluation** — case permissions, reviewers, coverage tolerance, accuracy and effort thresholds, and the cross-domain link cutoff within 90–95%. Confirm enabled templates, exchange tool, schema and mappings separately against the [advisor references](../MyEA_Advisor_Reference_Update_G13.md) and [toolkit findings](../MyEA_Evaluation_Toolkit_Update_G13.md).
