# MyEA G13 — Evaluation Toolkit and Archi GUI feasibility update

30 December 2026 | Feasibility evidence, not an evaluation of the implemented MyEA system.

## Reference priority and scope

Use the advisor-provided TOGAF 10, ADM, template deliverables, and ArchiMate 4 language references wherever they overlap with earlier research. Retain separately sourced papers, datasets, empirical tests and tool documentation only where they add evidence or address unresolved questions. The team-authored Evaluation Toolkit supplements these references; it does not replace them, and does not expand the six-module Phase 1 As-Is baseline scope.

## Actual Windows Archi GUI integration test (30 December)

The team imported the synthetic procurement sample `examples/procurement_th_a4.xml` using File → Import → Model From Open Exchange File in Archi. The overview opened, Thai labels were readable, and the Relations folder listed five relationships. The live model was exported again using Model To Open Exchange File, with validation enabled. The input and GUI re-export were independently compared by identifier, type, name, relationship source/target identifiers, and property names/values.

| Check | Actual result |
|---|---:|
| Elements | 4/4 |
| Relationships | 5/5 |
| Element properties | 15/15 |
| Relationship properties | 7/7 |
| Thai names and relationship labels | matched |
| Exchange XSD and toolkit relationship validation | passed |

The original and re-exported model contents matched for the checked fields. Two diagram connections overlap in the auto layout; the relationship entries and XML data are retained. This proves the tested synthetic sample can be imported and exported in Archi using an ArchiMate 3.x Exchange adapter while retaining ArchiMate 4 information in properties, not native ArchiMate 4 Exchange support or full-system interoperability.

Local evidence (not published as part of this public update):

| File | SHA-256 |
|---|---|
| `examples/procurement_th_a4.xml` | `eb29baad4b22c2e5583e9601de57aed280b29882222b7c5743ac4f5eafaa57d7` |
| `evidence/archi_gui_import_2026-12-30.png` | `50f29035efac02096a3ed0767e3b81b6f9082ff03053d631b4833a393d8c5404` |
| `evidence/archi_gui_roundtrip_2026-12-30.xml` | `2756a150171ed80ef2e13ae52fc478f481d219cd5c0f39be3340cacfaf1c8994` |

The [20 December Arkidor rejection](EAFlow_Arkidor_Check_G13.md) remains valid historical evidence for a different prototype file with an unrecognised 4.0 namespace. It is not retroactively a successful Arkidor test.

## Evaluation Toolkit

A separate local toolkit supports XML parsing, validation, mapping and scoring. Six regression tests were independently rerun successfully, including relationship-to-relationship endpoints, identical-model scoring, identifier/order changes, wrong-answer penalties, 3.x-to-4-to-3.x conversion, and metadata preservation on a synthetic sample. The IoT gold-vs-gold regression now scores 100%.

The Rostock research dataset ([DOI 10.5281/zenodo.18337616](https://doi.org/10.5281/zenodo.18337616)) contributes nine matched input/gold cases from the same fictional organization in ArchiMate 3.x. Scores below are macro F1 from the published model outputs rescored using the corrected team evaluator; they are not results of MyEA or the paper's original scoring method.

| Published model output | Typed element F1 | Typed relationship F1 |
|---|---:|---:|
| GPT-5 | 97.6% | 90.7% |
| Claude Opus 4.1 | 88.1% | 86.1% |

The nine cases are a feasibility pilot, not a diverse, independent final benchmark. Keep them separate from the previously prepared 153 controlled tasks and Canada 195 retrieval pairs.

## EA ModelSet bulk feasibility evidence

The local evidence bundle records EA ModelSet commit `4ebe30540dc85d4a048125ef0cc5e26d827ba202` and headless Archi 5.13.0 source commit `eac0418fd6f439fc8c586aef14c7a5483fc69061`.

- 977 model records examined, two excluded due to repeated identifiers after normalization; 975 retained.
- Recorded identical-model, mapped-model ArchiMate 4 rule validation, XSD validation, normalized 3.x-to-4-to-3.x round trip and headless Archi structural import/export results: 975/975.
- Identifier/order perturbation: 936/936; 39 retained models with more than 400 elements omitted from this check for runtime.
- 175 models containing 3.2-rule violations were retained without silently dropping their original relationships during the latest headless Archi import/export experiment.
- The independent audit checked consistency of the 975 recorded GUI-independent headless log entries with the CSV, and verified local script hashes. The full bulk Java harness was not independently rerun.
- The bulk loader uses a normalized projection of element/relationship identifiers, types, names and endpoints; it does not load all original metadata or views. The bulk result is structural preservation, not proof of full source-content preservation or semantic equivalence after mapping.

## Open decisions and implementation follow-up

1. **Confirm semantic mappings with the advisor.** Team proposals for Interaction, Gap, Representation and Service-to-Service relations remain choices, not approved requirements. In particular, do not assume that every representation is a Data Object or that replacing a relationship with Association preserves its meaning.
2. **Separate canonical model from exchange adapter.** Specify the 3.x Exchange adapter and preservation strategy instead of presenting the prototype 4.0 namespace as a verified exchange format. Keep the original advisor reference and historical prototype unchanged for traceability.
3. **Validate template coverage.** Review enabled TOGAF template fields against the advisor's references and confirm input/output/evidence mappings.
4. **Freeze research evaluation.** Confirm dataset rights, independent ground truth, splits, scoring rules and comparative baselines before evaluating MyEA. The source-level split must separate related cases to mitigate leakage.

Track follow-up in the [milestone table](EAFlow_Milestones_G13_Phase1.csv) without marking the planned work complete. The toolkit does not constitute implementation of the main MyEA system.

## Publication boundaries

No advisor reference archives, copied ArchiMate 4 relationship matrix, candidate model files with unresolved permission, raw source datasets, or toolkit binary archives are included in this public documentation update. The team retains local evidence and scripts for authorized review. A private Git repository alone does not establish copying or redistribution rights.
