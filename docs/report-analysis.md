# Recovered Report Analysis

## Evidence source

The source artifact is an individual computer architecture course report named for Gao Han. Its document relationship metadata is partially malformed, but the report text and tables remain readable through the DOCX package structure. File identity and claim anchors are recorded in the [evidence manifest](evidence-manifest.md).

No matching executable simulator, HDL project, circuit project, source-control history, or original test suite was found during the C/D/E/F scan. The exact original submission date could not be established reliably from the recovered material.

## Concepts verified in the report

The report describes several changes to a teaching computer or microprogrammed instruction set:

- an `ADD`-related data-path change from an `R0 + R0` operation toward an `R0 + 1` increment operation;
- an output operation that emits `R0 + 1` without modifying the value held in `R0`;
- a `DEC` instruction with binary opcode `1011`;
- microprogram addresses `3B` and `21` associated with the decrement implementation;
- a program that calculates `N + (N-1) + ... + 1` by repeatedly decrementing a counter.

These statements are the evidence base for the portfolio extension. They do not prove the exact electrical behavior, timing, or complete instruction encoding of the original platform.

## What this repository adds

The Python code is a new, simplified model created after the coursework with AI assistance. It turns the report concepts into executable, testable software while keeping the provenance visible. Its register count, memory size, instruction byte format, branch opcodes, trace schema, and Python API are portfolio design decisions rather than recovered facts.

## Accuracy boundary

This repository should be described as a report-grounded CPU simulator, not as an emulator of a named commercial processor and not as a gate-level reproduction of the original teaching computer. A more exact reconstruction would require the original circuit diagrams, control-store contents, clocking rules, and board documentation.
