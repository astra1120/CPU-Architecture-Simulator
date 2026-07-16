"""Reference programs for the demonstrator instruction set."""

from .isa import Opcode, encode

RESULT_ADDRESS = 0xF0


def triangular_sum_program(n: int) -> list[int]:
    """Return bytecode that computes n + (n-1) + ... + 1 modulo 256."""

    if not 0 <= n <= 0xFF:
        raise ValueError("n must fit in one byte")

    loop_address = 0x06
    end_address = 0x0B
    return [
        *encode(Opcode.LOAD_IMMEDIATE, register=1, operand=0),
        *encode(Opcode.LOAD_IMMEDIATE, register=0, operand=n),
        *encode(Opcode.JUMP_ZERO, operand=end_address),
        *encode(Opcode.ADD, register=1, operand=0),
        *encode(Opcode.DECREMENT, register=0),
        *encode(Opcode.JUMP_NOT_ZERO, operand=loop_address),
        *encode(Opcode.STORE, register=1, operand=RESULT_ADDRESS),
        *encode(Opcode.OUTPUT, register=1),
        *encode(Opcode.HALT),
    ]
