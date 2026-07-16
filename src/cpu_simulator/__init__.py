"""Small, educational 8-bit CPU simulator."""

from .core import CPU, InvalidOpcodeError, MaxCyclesExceeded, TraceEntry
from .isa import Opcode, encode

__all__ = [
    "CPU",
    "InvalidOpcodeError",
    "MaxCyclesExceeded",
    "Opcode",
    "TraceEntry",
    "encode",
]
