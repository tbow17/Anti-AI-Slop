# Subgoal graph

For work with meaningful dependencies, record each subgoal once with a short ID, dependency IDs, an observable exit condition and a status. Reuse the project plan. A short list suffices for sequential work.

| Status | Meaning |
| --- | --- |
| pending | Check awaits work or evidence |
| done | Current evidence meets the exit condition and dependencies |
| blocked | A named prerequisite remains unresolved |
| invalidated | Source, scope or prerequisites changed. Replan and retest this subgoal and affected dependents. |

Run a targeted check as each subgoal finishes. Link the actual result and its hash when recording it as done. Re-evaluate affected dependencies when reopening a phase. Run completion and compliance checks before delivery. The [V4 grade command](../06-Verification/README.md#optional-v4-assessment) checks graph structure and evidence references. It cannot prevent arbitrary tool calls.
