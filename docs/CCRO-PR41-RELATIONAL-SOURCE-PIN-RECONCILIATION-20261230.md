# PR #41 historical branch: source integrity recovery

Scope: preserve the five commits after the shared ancestor 36de965f21bb456694e911634891f1c3f08c2a12 and repair the exact historical branch head 299bbcb2d245a3bb86ffafa93095d5e551356da4. The later cumulative branch and main remain untouched.

## Observed failure and prior evidence

GitHub Actions [push 52655620658/job 162951218892](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52655620658/job/162951218892) checked out exact head 299bbcb2; [PR 52655627319/job 162951241485](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52655627319/job/162951241485) checked out merge-test a47914061af761b51ff84de7b50432ed38bffa0e. Both ran 283 unittest tests with 32 failures, 1 error, and skipped the schema step. The fail-closed preflight reported source blob mismatch; dependent semantic cycle checks failed or stayed incomplete. Local editable-install baseline reproduced exactly.

Older runs are not erased: [v1 52321433211](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52321433211) 274 tests, 32 failures and 1 error from source hash mismatch; [v4 52322952383](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52322952383) 277 tests, 2 failures due to stale source count expectation 24 rather than 27. [Shared ancestor run 52370098435](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52370098435) passed 279 tests. These are different exact subjects, not replacement statuses.

## Source reconciliation

Canonical and packaged relational-core models before this correction both had Git blob 716a6c297de2733196f262bcde6a9080506b9955. Audit verified 25 of 27 active source pins matched current head; two drifted because of a real source change and its two tests, not an opaque external mutation.

| Source | Prior pinned Git blob (at shared ancestor) | Current Git blob (299bbcb2) | Reason |
|---|---|---|---|
| src/ccro_cycle/relational_core.py | 7c4b6ad478bdf24c3dc15037ff73dab177fd1037 | 1ca8d6534ea86b203ae7edbfa767967dfe3b4c6b | 2e2413857c857c421db53142da1305c2ab6b3356 rejects opaque objects and non-finite numerical evidence, preserves finite numbers including zero, and explicitly distinguishes presence from authentication. |
| tests/test_generative_genealogy.py | 6672452bb79a396b9f7fef7e65ecaa5ab6aea889 | 181fb58c31572f91b8f509a4a217438d23671b9e | 6af2c7685ac5d608b2302fc6a3c804feacdae028 adds tests for opaque/NaN/Inf rejection and finite numeric values. |

Other post-ancestor commits remain: fbcc757d3b4580e5c9ffc98669314abcd4f86336 retrospective documentation, 6fdc418dbe685c3a6f4e56a339cde5a72fc28568 ladder target compatibility, 299bbcb2d245a3bb86ffafa93095d5e551356da4 ladder regression tests. No change to those mechanisms, no deletion, no rewrite. The exact two replacement source pins are synchronized in the canonical and packaged model copies; all other source references and model content remain unchanged. The new regression verifies all declared pins, byte parity, and that altered bytes for each source independently still block preflight. The old blob references remain recoverable at the exact ancestor, not silently accepted as current.

**Foundation:** immutable source identity and provenance. **Principle:** valid bounded evidence and independent verification, no automatic promotion. **Law (software invariant):** every active source ref matches exact source bytes; both packaged and canonical models remain byte-identical. **Rule:** reconcile only semantically reviewed changes, retain prior source/commit evidence, prove negative and positive behavior, require CI on the repaired exact commit. This is a local code/test repair, not proof of external runtime or a new canonical RG.

## Branch and CI boundaries

Historical PR #47 (8cf52904f8004cac5f7e995ec7ea219b089e63db) ran its separate self-application recovery gate (15 tests and 7-mechanism schema). PR #69 (3689363fbb88289f074092f1f8f530329193b689) had no runs at audit time: the inherited dual-triad workflow triggers only push on the #41 branch and PRs targeting the #40 integration branch. GitHub compare #41/#69 showed divergence at 36de965f, with #69 232 ahead and 5 behind; do not merge or claim their test receipts are interchangeable. The #41 code correction shall be validated by its existing workflow; local execution is not remote CI.

## Reconciliation of actual base-side addendum (second pass)

Push run [52879218730](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52879218730) on 409842b453590b69bbd7a76c405273b0852f113a passed 286 tests and schema validation; PR merge-test [52879223935](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52879223935) checked out 3a1a61916f6e8dfe0173036b7753be088552fdb9 and failed (36 failures, 1 error) due to a third, base-side source change. The actual base 28af71b547befc337cc818345a2009ba349e2314 was one commit ahead of the formerly recorded base 5cad6c2ed1638227e4b19450d7820a35e4b9b48a, changing only this document with 13 additions and zero deletions. Old document bytes form the exact prefix of the new addendum; reviewed semantics preserve provenance, explicit gaps, retrospective descent, and distinguish proposed from executed. Import the exact base document bytes without altering content or source history, pin both model mirrors to Git blob 3414d8a465f4f5cb50dd1b7fb603a4d67aef5442 instead of prior 07c223f9ff722ea187e10e8834c700348b1bdeec, include negative drift test for the document. No merge, no base mutation, no preflight bypass. Recheck both push and merge-test runs on new head before claiming CI success.
