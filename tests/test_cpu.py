import unittest

from cpu_simulator.core import CPU, InvalidOpcodeError, MaxCyclesExceeded
from cpu_simulator.isa import Opcode, encode


class CPUTest(unittest.TestCase):
    def test_load_add_store_and_output(self):
        cpu = CPU()
        program = [
            *encode(Opcode.LOAD_IMMEDIATE, register=0, operand=5),
            *encode(Opcode.LOAD_IMMEDIATE, register=1, operand=7),
            *encode(Opcode.ADD, register=0, operand=1),
            *encode(Opcode.STORE, register=0, operand=0xF0),
            *encode(Opcode.OUTPUT, register=0),
            *encode(Opcode.HALT),
        ]

        cpu.load(program)
        trace = cpu.run()

        self.assertEqual(cpu.registers[0], 12)
        self.assertEqual(cpu.memory[0xF0], 12)
        self.assertEqual(cpu.output, [12])
        self.assertEqual(trace[-1].mnemonic, "HALT")

    def test_dec_uses_opcode_high_nibble_1011(self):
        self.assertEqual(int(Opcode.DECREMENT), 0b1011)
        cpu = CPU()
        cpu.registers[2] = 1
        cpu.load([*encode(Opcode.DECREMENT, register=2), *encode(Opcode.HALT)])

        cpu.run()

        self.assertEqual(cpu.registers[2], 0)
        self.assertTrue(cpu.zero)

    def test_decrement_wraps_to_eight_bits(self):
        cpu = CPU()
        cpu.registers[0] = 0
        cpu.load([*encode(Opcode.DECREMENT, register=0), *encode(Opcode.HALT)])

        cpu.run()

        self.assertEqual(cpu.registers[0], 0xFF)
        self.assertFalse(cpu.zero)

    def test_output_plus_one_does_not_modify_source_register(self):
        cpu = CPU()
        cpu.registers[3] = 0x2A
        cpu.load([*encode(Opcode.OUTPUT_PLUS_ONE, register=3), *encode(Opcode.HALT)])

        cpu.run()

        self.assertEqual(cpu.registers[3], 0x2A)
        self.assertEqual(cpu.output, [0x2B])

    def test_arithmetic_wraps_at_255(self):
        cpu = CPU()
        cpu.registers[0] = 250
        cpu.registers[1] = 10
        cpu.load([*encode(Opcode.ADD, register=0, operand=1), *encode(Opcode.HALT)])

        cpu.run()

        self.assertEqual(cpu.registers[0], 4)

    def test_invalid_opcode_is_rejected(self):
        cpu = CPU()
        cpu.load([0x70])

        with self.assertRaises(InvalidOpcodeError):
            cpu.step()

    def test_cycle_limit_stops_infinite_program(self):
        cpu = CPU()
        cpu.zero = False
        cpu.load([*encode(Opcode.JUMP_NOT_ZERO, operand=0)])

        with self.assertRaises(MaxCyclesExceeded):
            cpu.run(max_cycles=5)

    def test_load_resets_flags_before_a_new_program(self):
        cpu = CPU()
        cpu.zero = True
        cpu.load(
            [
                *encode(Opcode.JUMP_ZERO, operand=4),
                *encode(Opcode.HALT),
                *encode(Opcode.HALT),
            ]
        )

        entry = cpu.step()

        self.assertFalse(cpu.zero)
        self.assertEqual(entry.next_pc, 2)


if __name__ == "__main__":
    unittest.main()
