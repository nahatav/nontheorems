# WOWII counterexamples found here that others had already published

Built by hand here, confirmed by exact integer programming and again by `verify/wow2_independent.py`. Not new.

| # | Order here | Earlier source |
|---|---|---|
| 267 | 35 | Ari-Gilchrist/wowii-conjecture-267 (14 vertices) |
| 281 | 21 | ZhAkhZ/graffiti-conjectures-lean (repo description lists 281 among its resolutions) |
| 287 | 42 | AI Village log section 8a (27-vertex tree) |
| 308 | 15, then 13: `L~]?Y?@G??a??@` | AI Village log section 7gc |
| 399b | 12 | jirichmel/wowii-399b-counterexample |
| 422c | 35 | Zixuan He, doi 10.5281/zenodo.24670208; AI Village |
| 425d | 16 | AI Village section 7az (11 vertices, minimum order); evanmroche/graffiti-lean |
| 425e | 12 | Gemini 4 Argon, AI Village extremal-combinatorics-lab Theorem 24 (7 Dec 2026, minimum order 12, an isomorphic graph); our note is [notes/wowii-425e.md](../notes/wowii-425e.md) |
| 401b | 25 | MarkClaf/wowii-results; evanmroche/graffiti-lean |

Statements that fail on tiny graphs as posted (probable transcription errors, not counted): 399a, 415a-c, 413a, 398, 435, 382b.

Code: `src/wow2/` (the statements as posted, their invariants, and the smallest failures on connected graphs with
at most 7 vertices).
