"""Instruction encoding for the demonstrator CPU.

The high nibble stores the opcode. Register instructions use the low two bits
for R0-R3. Instructions that need an immediate value, source register, memory
address, or branch target consume the following byte.
"""

from enum import IntEnum


class Opcode(IntEnum):
    NOP = 0x0
    LOAD_IMMEDIATE = 0x1
    ADD = 0x2
    JUMP_ZERO = 0x9
    OUTPUT = 0xA
    DECREMENT = 0xB
    OUTPUT_PLUS_ONE = 0xC
    STORE = 0xD
    JUMP_NOT_ZERO = 0xE
    HALT = 0xF


_REGISTER_OPS = {
    Opcode.LOAD_IMMEDIATE,
    Opcode.ADD,
    Opcode.OUTPUT,
    Opcode.DECREMENT,
    Opcode.OUTPUT_PLUS_ONE,
    Opcode.STORE,
}

_OPERAND_OPS = {
    Opcode.LOAD_IMMEDIATE,
    Opcode.ADD,
    Opcode.JUMP_ZERO,
    Opcode.STORE,
    Opcode.JUMP_NOT_ZERO,
}


def encode(
    opcode: Opcode,
    *,
    register: int = 0,
    operand: int | None = None,
) -> list[int]:
    """Encode one instruction into one or two bytes."""

    opcode = Opcode(opcode)
    if opcode in _REGISTER_OPS and not 0 <= register <= 3:
        raise ValueError("register must be between 0 and 3")
    if opcode in _OPERAND_OPS and operand is None:
        raise ValueError(f"{opcode.name} requires an operand")
    if opcode not in _OPERAND_OPS and operand is not None:
        raise ValueError(f"{opcode.name} does not accept an operand")
    if operand is not None and not 0 <= operand <= 0xFF:
        raise ValueError("operand must fit in one byte")
    if opcode is Opcode.ADD and operand is not None and not 0 <= operand <= 3:
        raise ValueError("ADD source register must be between 0 and 3")

    instruction = (int(opcode) << 4) | (register if opcode in _REGISTER_OPS else 0)
    return [instruction] if operand is None else [instruction, operand]
