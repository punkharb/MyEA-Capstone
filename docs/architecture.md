# MyEA Phase 1 architecture

This design covers the [six As-Is modules](../EAFlow_Project_Scope_G13_Phase1.md) in [specification §9.1](../sw_spec.md). The [project plan](../EAFlow_Project_Plan_G13_Phase1.md) proposes a React client, one FastAPI service and a worker for long imports and index rebuilds. The API checks read, propose and approve permissions separately for the project and each affected domain.

## First integration

Use the [example ChangeSet](../contracts/example.json) and its [JSON Schema](../contracts/changeset.schema.json) to work in parallel. The contract carries a proposal. The authenticated reviewer makes a separate decision.

| Owner | First working interface | Check before integration |
|---|---|---|
| A · Data and AI | Produce a ChangeSet from a manual and a registry. Attach the source version, location and quoted evidence to each proposal. | Two documents can use the same local ID for different systems. Keep both candidates and ask for clarification when evidence is insufficient. |
| B · Model and graph | Validate proposed changes against the base revision. Return diagnostics tied to the affected IDs. Build the approved XML and its indexes. | Reject duplicate IDs and unresolved references. Removing a relationship and adding another must preserve the IDs of all surviving relationships. |
| C · System and UX | Configure the ADM iteration, templates and permissions. Show proposals beside evidence, capture decisions and request publication. | A rejected or pending item leaves the approved model unchanged. The reviewer can reopen the decision and its evidence. |

The pilot starts with Business, Application and Technology (including Physical). Phase 1 also covers Motivation, Strategy, Common and Implementation & Migration. The Baseline Plateau records the current state. Target design and migration planning belong to later phases.

### Staging contract

Version `1.0` covers proposed additions. Send at least one element or relationship. A relationship may refer to a proposed ID or to an ID in the same project's base revision. Each item must cite at least one evidence record in the draft. Resolve `sourceLocalId` in the context of the originating document and revision. The example is synthetic and independent of the pilot answer key.

Use `projectId` and `changeSetId` together for retries. Replaying the same request returns its recorded outcome. Reject different content under an existing key. Return validation findings with the affected item ID, field and reason. Keep review events separate from proposal input. Each decision records the reviewer, time, base revision, affected proposal IDs, action and reason.

JSON Schema checks the draft's shape. The model service must still check ID uniqueness, references, source locations, permitted types and relationships against the selected rule set, and the current revision. A schema pass grants no permissions.

## From proposal to published revision

1. **Stage.** Validate the payload shape, evidence references, endpoints, types, multiplicity and applicable relationship rules. Keep original documents in a private store. Keep proposals, permissions, decisions and the audit log in persistent SQLite.
2. **Review.** An authorized reviewer can edit, merge, split, reject, approve or request evidence. A merge preserves aliases, evidence and redirected relationships. A conflict resolution records the chosen value in the model and the reason in the audit log.
3. **Commit.** Under a project lock, recheck approval and `baseRevision`. Return stale proposals for review. Validate the resulting XML, commit it to the project's model Git repository and record the commit against `projectId` and `changeSetId`.
4. **Publish.** Rebuild graph, text and vector indexes from that XML. Serve the last complete revision until all indexes match the new commit. On interruption, resume the recorded job and reuse any existing commit. Back up the document store and persistent SQLite alongside Git.
5. **Certify.** Check conformance, cross-domain links, unresolved conflicts and duplicates, evidence and template coverage. Generate views, the As-Is report and exports from the same approved revision. Report missing checks explicitly.

## Impact and exchange

For the [dependency pilot](../EAFlow_Evidence_G13.md), follow consumer → provider edges backwards from the changed provider. In Web → API → DB, changing DB affects API directly and Web indirectly. Use shortest distance, exclude the starting item and show a supporting path per result. Distinguish insufficient evidence from no path. For other relationship types, apply their own direction and derivation rules.

Keep the canonical XML separate from the experimental Exchange 3.x adapter. Compare IDs, types, endpoints, profiles and domains after re-import and record any loss. The [Archi trial](../MyEA_Evaluation_Toolkit_Update_G13.md) covered one synthetic GUI sample. The [advisor review](../MyEA_Advisor_Reference_Update_G13.md) still leaves the exchange schema, tool and mapping choices open.

## Regression cases

Use these cases when implementing the corresponding features. The historical prototype stays available for comparison.

| Operation | Observable result required in MyEA |
|---|---|
| Remove `rel-6`, then approve Notification Gateway | All exported IDs remain unique. The original `rel-13` still refers to the same relationship. |
| Merge the SAP pair versus keeping both | A merge preserves both source references and the alias. Keeping both produces two distinguishable identities. |
| Choose Retired versus Active-Decommissioning | The selected lifecycle value can be read back after export and re-import. |
| Change provider `result` in controlled case CH8 | Return no recorded dependents. Do not traverse into its providers. |
| Submit an invalid relationship or omit its validation rule set | Show a diagnostic or an unverified status. A missing check cannot pass certification. |
