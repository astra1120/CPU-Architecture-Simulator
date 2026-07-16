# Instruction Set

## Encoding

The opcode is the high nibble of the first instruction byte. For register instructions, the low two bits select `R0` through `R3`. A second byte is fetched where shown.

| High nibble | Mnemonic | Length | Operation |
| --- | --- | ---: | --- |
| `0000` | `NOP` | 1 | No architectural state change |
| `0001` | `LDI Rn, imm8` | 2 | Load an immediate byte and update `Z` |
| `0010` | `ADD Rd, Rs` | 2 | Add source register into destination modulo 256 |
| `1001` | `JZ addr8` | 2 | Jump to the absolute address when `Z = 1` |
| `1010` | `OUT Rn` | 1 | Emit the selected register byte |
| `1011` | `DEC Rn` | 1 | Decrement modulo 256 and update `Z` |
| `1100` | `OUT+1 Rn` | 1 | Emit `(Rn + 1) mod 256` without changing `Rn` |
| `1101` | `STORE Rn, addr8` | 2 | Write the selected register to memory |
| `1110` | `JNZ addr8` | 2 | Jump to the absolute address when `Z = 0` |
| `1111` | `HALT` | 1 | Stop execution |

## Report relationship

`DEC` keeps the report's `1011` opcode. `OUT+1` directly models the report's non-mutating output behavior. Other opcodes and encodings are new choices made for this software demonstrator and should not be read as recovered control-store values.
