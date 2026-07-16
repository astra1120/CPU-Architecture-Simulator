"""Command-line demonstration for the CPU simulator."""

import argparse

from .core import CPU
from .programs import RESULT_ADDRESS, triangular_sum_program


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an 8-bit triangular-sum program")
    parser.add_argument("n", type=int, nargs="?", default=5, help="input byte (default: 5)")
    parser.add_argument("--trace", action="store_true", help="print every executed instruction")
    args = parser.parse_args()

    cpu = CPU()
    program = triangular_sum_program(args.n)
    cpu.load(program)
    trace = cpu.run()

    if args.trace:
        print("cycle  pc  instruction             R0  R1  R2  R3  Z")
        for entry in trace:
            regs = "  ".join(f"{value:02X}" for value in entry.registers)
            print(
                f"{entry.cycle:>5}  {entry.pc:02X}  "
                f"{entry.mnemonic:<22} {regs}  {int(entry.zero)}"
            )

    print(f"input:  {args.n} (0x{args.n:02X})")
    print(f"result: {cpu.memory[RESULT_ADDRESS]} (0x{cpu.memory[RESULT_ADDRESS]:02X})")
    print(f"cycles: {cpu.cycles}")


if __name__ == "__main__":
    main()
