# CPU Architecture Simulator

> A test-driven 8-bit fetch-decode-execute simulator derived from concepts documented in an undergraduate computer architecture report.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-11%20passing-2ea44f)](#how-to-run)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

## Overview

CPU Architecture Simulator is a compact software model of a byte-addressable CPU with four 8-bit registers, 256 bytes of memory, an instruction register, a program counter, a zero flag, and a traceable execution cycle.

The recovered coursework report discusses instruction and microprogram changes but no executable CPU source was found. This repository is therefore an **AI-assisted portfolio extension**, not a claim that the Python simulator was the original submitted implementation. See the [report analysis](docs/report-analysis.md) and [evidence manifest](docs/evidence-manifest.md).

## Features

- Fetch, decode, and execute one encoded instruction per simulator cycle
- Four 8-bit registers and 256 bytes of byte-addressable memory
- Variable-length one-byte and two-byte instructions
- Arithmetic wraparound, zero flag, conditional branches, memory writes, and output
- Report-inspired `DEC` (`1011`) and non-mutating `OUT+1` behavior
- Complete state trace after every executed instruction
- Cycle limit that safely stops accidental infinite loops
- Reference program for `N + (N-1) + ... + 1`

## Technology Stack

- Python 3.10+
- Python standard library only
- `unittest` for behavior and regression tests
- SVG for repository-native architecture and trace diagrams

## Architecture

![CPU datapath](assets/datapath.svg)

The control unit fetches a byte through the program counter, separates its opcode and register fields, optionally fetches a second operand byte, then updates the register file, ALU flags, memory, branch target, or output port. See [architecture notes](docs/architecture.md).

## Implementation

An instruction byte uses the high nibble for its opcode. Register instructions use the low two bits for `R0`-`R3`. `LDI`, `ADD`, `JZ`, `STORE`, and `JNZ` consume the next byte as an operand.

```text
bits 7..4          bits 3..2     bits 1..0
+----------------+-------------+-------------+
| 4-bit opcode   | reserved    | register    |
+----------------+-------------+-------------+
```

The simulator records the program counter before and after execution, raw instruction, mnemonic, register snapshot, zero flag, output value, and memory write. The full encoding is documented in the [instruction set](docs/instruction-set.md).

## My Contribution

Verified original material attributable to Gao Han:

- the recovered individual computer architecture report;
- analysis of an increment-style `ADD` modification;
- `OUT` behavior that emits `R0 + 1` without changing `R0`;
- a `DEC` instruction with opcode `1011` and reported microaddresses `3B` and `21`;
- a cumulative-sum program using decrement and branching.

Later portfolio work, completed with AI assistance:

- designed this simplified software ISA and CPU model;
- implemented the Python fetch-decode-execute loop and state trace;
- added automated tests, documentation, diagrams, and a reproducible demo.

The simulator is not presented as a gate-level or cycle-accurate reproduction of the original teaching machine.

## Demo

The included program computes `5 + 4 + 3 + 2 + 1`, stores `0x0F` at memory address `0xF0`, and sends the same value to the output port.

![Triangular sum execution trace](screenshots/triangular-sum-trace.svg)

## How To Run

No third-party Python packages are required.

```powershell
$env:PYTHONPATH = "src"
python -m cpu_simulator 5 --trace
```

Run the test suite:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

Expected summary:

```text
input:  5 (0x05)
result: 15 (0x0F)
cycles: 21
```

## Future Improvements

- Add an assembler with labels instead of hand-computed byte addresses
- Model separate instruction and data buses with configurable access latency
- Add carry, negative, and overflow flags
- Import microinstruction definitions from a machine-readable control store
- Add a desktop or web visualization for stepping through register changes
- Compare instruction counts across alternative cumulative-sum programs

## License

Released for educational use under the [MIT License](LICENSE).
