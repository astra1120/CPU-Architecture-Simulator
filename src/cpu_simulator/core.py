"""Fetch-decode-execute core for a compact 8-bit CPU model."""

from dataclasses import dataclass

from .isa import Opcode


class CPUError(RuntimeError):
    """Base class for simulator execution failures."""


class InvalidOpcodeError(CPUError):
    """Raised when the instruction register contains an unknown opcode."""


class MaxCyclesExceeded(CPUError):
    """Raised when execution does not halt within the configured cycle limit."""


@dataclass(frozen=True)
class TraceEntry:
    cycle: int
    pc: int
    next_pc: int
    instruction: int
    mnemonic: str
    registers: tuple[int, int, int, int]
    zero: bool
    memory_write: tuple[int, int] | None = None
    output_value: int | None = None


class CPU:
    """An 8-bit CPU with four registers and 256 bytes of memory."""

    MEMORY_SIZE = 256
    REGISTER_COUNT = 4

    def __init__(self) -> None:
        self.memory = bytearray(self.MEMORY_SIZE)
        self.registers = [0] * self.REGISTER_COUNT
        self.pc = 0
        self.ir = 0
        self.zero = False
        self.halted = False
        self.cycles = 0
        self.output: list[int] = []
        self.trace: list[TraceEntry] = []

    def reset(self) -> None:
        """Reset memory and all architectural state."""

        self.memory[:] = bytes(self.MEMORY_SIZE)
        self.registers[:] = [0] * self.REGISTER_COUNT
        self.pc = 0
        self.ir = 0
        self.zero = False
        self.halted = False
        self.cycles = 0
        self.output.clear()
        self.trace.clear()

    def load(self, program: list[int] | bytes | bytearray, start: int = 0) -> None:
        """Load bytes and reset execution state while preserving register inputs."""

        data = bytes(program)
        if not 0 <= start < self.MEMORY_SIZE:
            raise ValueError("start address must fit in memory")
        if start + len(data) > self.MEMORY_SIZE:
            raise ValueError("program does not fit in memory")
        self.memory[:] = bytes(self.MEMORY_SIZE)
        self.memory[start : start + len(data)] = data
        self.pc = start
        self.ir = 0
        self.zero = False
        self.halted = False
        self.cycles = 0
        self.output.clear()
        self.trace.clear()

    def _fetch_operand(self) -> int:
        operand = self.memory[self.pc]
        self.pc = (self.pc + 1) & 0xFF
        return operand

    def _set_register(self, index: int, value: int) -> None:
        value &= 0xFF
        self.registers[index] = value
        self.zero = value == 0

    def step(self) -> TraceEntry:
        """Execute one complete fetch-decode-execute cycle."""

        if self.halted:
            raise CPUError("CPU is halted")

        start_pc = self.pc
        instruction = self.memory[self.pc]
        self.ir = instruction
        self.pc = (self.pc + 1) & 0xFF
        raw_opcode = instruction >> 4
        register = instruction & 0x03

        try:
            opcode = Opcode(raw_opcode)
        except ValueError as error:
            raise InvalidOpcodeError(
                f"unknown opcode 0x{raw_opcode:X} at address 0x{start_pc:02X}"
            ) from error

        memory_write = None
        output_value = None

        if opcode is Opcode.NOP:
            mnemonic = "NOP"
        elif opcode is Opcode.LOAD_IMMEDIATE:
            value = self._fetch_operand()
            self._set_register(register, value)
            mnemonic = f"LDI R{register}, 0x{value:02X}"
        elif opcode is Opcode.ADD:
            source = self._fetch_operand()
            if source >= self.REGISTER_COUNT:
                raise CPUError(f"invalid source register R{source}")
            self._set_register(register, self.registers[register] + self.registers[source])
            mnemonic = f"ADD R{register}, R{source}"
        elif opcode is Opcode.JUMP_ZERO:
            target = self._fetch_operand()
            if self.zero:
                self.pc = target
            mnemonic = f"JZ 0x{target:02X}"
        elif opcode is Opcode.OUTPUT:
            output_value = self.registers[register]
            self.output.append(output_value)
            mnemonic = f"OUT R{register}"
        elif opcode is Opcode.DECREMENT:
            self._set_register(register, self.registers[register] - 1)
            mnemonic = f"DEC R{register}"
        elif opcode is Opcode.OUTPUT_PLUS_ONE:
            output_value = (self.registers[register] + 1) & 0xFF
            self.output.append(output_value)
            mnemonic = f"OUT+1 R{register}"
        elif opcode is Opcode.STORE:
            address = self._fetch_operand()
            value = self.registers[register]
            self.memory[address] = value
            memory_write = (address, value)
            mnemonic = f"STORE R{register}, [0x{address:02X}]"
        elif opcode is Opcode.JUMP_NOT_ZERO:
            target = self._fetch_operand()
            if not self.zero:
                self.pc = target
            mnemonic = f"JNZ 0x{target:02X}"
        elif opcode is Opcode.HALT:
            self.halted = True
            mnemonic = "HALT"
        else:  # pragma: no cover - Enum handling above is exhaustive.
            raise InvalidOpcodeError(f"unimplemented opcode {opcode!r}")

        self.cycles += 1
        entry = TraceEntry(
            cycle=self.cycles,
            pc=start_pc,
            next_pc=self.pc,
            instruction=instruction,
            mnemonic=mnemonic,
            registers=tuple(self.registers),
            zero=self.zero,
            memory_write=memory_write,
            output_value=output_value,
        )
        self.trace.append(entry)
        return entry

    def run(self, max_cycles: int = 1_000) -> tuple[TraceEntry, ...]:
        """Run until HALT, returning an immutable snapshot of the trace."""

        if max_cycles <= 0:
            raise ValueError("max_cycles must be positive")
        executed = 0
        while not self.halted:
            if executed >= max_cycles:
                raise MaxCyclesExceeded(f"program exceeded {max_cycles} cycles")
            self.step()
            executed += 1
        return tuple(self.trace)
