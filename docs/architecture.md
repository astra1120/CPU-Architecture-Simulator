# Architecture

## Architectural state

| Component | Model |
| --- | --- |
| Data width | 8 bits |
| Address width | 8 bits |
| Memory | 256 bytes, unified program and data |
| Registers | `R0`, `R1`, `R2`, `R3` |
| Program counter | 8 bits, wraps modulo 256 |
| Flags | Zero (`Z`) |
| Output | Ordered list of emitted bytes |

## Execution cycle

1. Fetch the instruction byte at `PC` and increment `PC`.
2. Decode the high-nibble opcode and low-bit register selector.
3. Fetch a second byte when the instruction needs an immediate, register index, address, or target.
4. Execute the ALU, register, memory, branch, or output operation.
5. Record an immutable trace entry containing the resulting state.

The simulator deliberately treats each complete instruction as one trace cycle. It does not claim that every instruction uses one hardware clock on the original coursework platform.

## Safety and determinism

- All register arithmetic is masked to eight bits.
- Programs that do not halt are stopped by a configurable cycle limit.
- Unknown opcodes and invalid source register operands raise explicit errors.
- The reference program uses absolute byte addresses, which keeps the encoding visible but motivates a future assembler.
