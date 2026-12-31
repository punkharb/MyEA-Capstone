# EAFlow | Data for starting experiments

G13 · 19 December 2026 · Note to support discussion. There are no experiment results yet, and the proposed scope has not been adjusted.

## Data found and its limitations

| Source | What to use it for | Limitations |
|---|---|---|
| [EA ModelSet](https://zenodo.org/records/8192011) | It has 863 models in several formats. Try selecting small, medium and large XML files. Check the number of elements, their types and the relationship targets after export and re-import. | .archimate files are Archi's own format, separate from Exchange XML. The schema version and usage rights of the selected samples must be checked. |
| [BIS 2026 dataset](https://zenodo.org/records/18337616) and [paper](https://doi.org/10.1007/978-3-032-26363-6_2) | There is already work on using LLMs to generate ArchiMate models. Use it as the starting point for the Phase 1 comparison. | The files inside have not been checked yet. It is not known whether they have complete text paired with the models, or a complete answer key for merging duplicate names. |
| [ArchiSurance](https://github.com/archimate-models/archisurance) | A fictional case for studying model structure and relationships across systems. | It can be used to rehearse the demo. Measuring results with a real organization still requires requesting data and reviewers. |
| [Archi User Guide](https://www.archimatetool.com/downloads/archi/Archi%20User%20Guide.pdf) and [Innovator import](https://help.innovator.de/Enterprise/en-us/Content/I4EA/ArchiMateImport.htm) | Check XML exchange between tools. | Innovator states 3.0–3.2, so it cannot yet be concluded that it works with ArchiMate 4 as required by the spec. The tool, version and XSD must be confirmed with the advisor. |

## Research question worth testing

How much can adding context about system relationships reduce both wrong name merges and the time for review and correction, when several documents call the same system by different names or call different systems by similar names?

**Compare matching methods.** Use the same documents for name-based matching, direct LLM use, and an LLM given context from the graph, with the same model version and the same budget. Before human review, measure Precision, Recall and F1 for the pairs that should be merged. Then measure the review and correction time until approval, and compare it with manual work. Separate development cases from test cases by whole organization, to prevent the same names from appearing in both sets.

## Fictional pilot case for a 3-person team

1. **Prepare evidence.** In the manual, have the registration system read the database REG_DB. Have the system registry call the same database RegistrationDB, with a separate RegistrationArchive for storing history. Have the reviewer identify the pairs that should be merged and the pairs that must not be merged, with page or row references.
2. **Verify XML exchange.** Save the approved model, open it in the target tool, export it and read it back. Check the ID, type and direction of the relationships. If the IDs change, a mapping table must be made for tracing back.
3. **Check migration dependencies.** Have the reviewer identify the affected systems before seeing the tool's answers. Create a target that moves only REG_DB. Require the data to be copied and the totals checked before the system is switched over. Test a correct plan, a plan that switches over before checking, and a plan whose tasks form a cycle. Measure missed systems and ordering errors separately.

**Prioritize one end-to-end pilot.** It is a risk for a 3-person team to commit to all 7 domains and every import channel before testing the first case. The time and errors from this case should be discussed with the advisor to set the acceptance criteria for Phase 2, especially who reviews the answer keys for Gap, the impact boundary, and task orders where several answers are acceptable.

