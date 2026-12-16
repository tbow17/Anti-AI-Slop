# Model profiles

Choose by observed capability and task needs. Names indicate instruction density. All profiles retain task safeguards, required evidence and access boundaries.

| Profile | Guidance | Initial prefix budget |
| --- | --- | --- |
| `frontier` | Outcome and acceptance checks first. Load a card's exit condition and only the details triggered by the work. | Aim for at most 1,500 tokens |
| `standard` | Default. Use core, current phase and triggered standards. Add an example when it changes a decision. | Aim for 800–2,000 tokens |
| `explicit` | Use full applicable rules plus worked examples for unresolved or repeatedly missed obligations. | Measure in the host |

Record the selected profile in the [optional V4 task record](../06-Verification/Schemas/state.v4.json). After two verification failures, inspect the actual cause and, if clearer guidance would help, escalate one step. If the budget is exceeded, reduce optional instruction density where safeguards can be preserved. Keep the mandatory prefix stable for the current session. Change the density of context supplied after that prefix or begin a new controlled session.

A local evidence check can confirm that recorded artifact files exist and have the stated hashes. It cannot determine what the model actually received. Use host traces for that check.
