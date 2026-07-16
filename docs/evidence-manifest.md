# Evidence Manifest

## Source artifact

| Field | Value |
| --- | --- |
| Sanitized identifier | `cpu-report-gao-han.docx` |
| SHA-256 | `8efceb1884bc9121f4e197ef301d34278a55627954e84d910818cee4d83d1fe9` |
| Size | 2,772,756 bytes |
| Recovered modification time | 2026-06-24 15:03:14 +08:00 |
| Reviewed | 2026-07-16 |

The original filename contains a student identifier and is intentionally not published. The report itself is also excluded because it contains personal/course information and embedded material not required to run this repository.

## Extraction note

The DOCX relationship metadata contains a malformed target, so stable rendered page references could not be established without altering the evidence file. Review used the unmodified ZIP package and the ordered text/table content in `word/document.xml`. The SHA-256 above identifies the exact reviewed artifact.

## Claim anchors

| Portfolio claim | Evidence anchor in ordered report content | Used here as |
| --- | --- | --- |
| Increment-style `ADD` change | Section comparing the original `R0 + R0` path with `R0 + 1` | Conceptual provenance only |
| Non-mutating incremented output | `OUT` discussion stating that the emitted value is `R0 + 1` while `R0` is unchanged | `OUT+1` instruction semantics |
| Decrement opcode | `DEC` instruction table containing binary opcode `1011` | Preserved high-nibble opcode |
| Decrement microprogram | `DEC` control discussion containing addresses `3B` and `21` | Documented, not emulated |
| Cumulative sum | Program discussion for `N + (N-1) + ... + 1` using decrement and branching | Reference program behavior |

The Python register count, memory size, other opcodes, branch addresses, trace format, and one-instruction-per-trace-cycle model are new portfolio design decisions. They are not asserted to be recovered hardware facts.
