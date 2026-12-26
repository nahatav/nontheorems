# Playbooks

The method, written so that any capable AI agent, or a person, can follow it. Each stage says what goes in,
what to do, what comes out, and when to stop. Nothing here depends on a particular model or tool.

| Stage | Input | Output |
|---|---|---|
| [1. Collect](1-collect.md) | papers, problem lists, sequence databases | candidate statements with sources |
| [2. Triage](2-triage.md) | a candidate statement | keep or drop, with the reason |
| [3. Prove](3-prove.md) | a kept conjecture | a proof, or the shape of a likely counterexample |
| [4. Estimate](4-estimate.md) | the shape, and small-case data | how far a search must go to be informative |
| [5. Search](5-search.md) | shape and range | a candidate, or a stated range with nothing found |
| [6. Verify](6-verify.md) | a candidate | a confirmed counterexample, or a rejected one |
| [7. Record](7-record.md) | any outcome | a registry entry and a problem file |

Stages 3, 4 and 5 are a loop, not a line: a failed proof says where to search, a search that finds nothing
says which properties always hold, and the estimate says when to stop searching and go back to proving.
Run them in whatever order the evidence suggests, and write down why.
