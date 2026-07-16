import unittest

from cpu_simulator.core import CPU
from cpu_simulator.programs import RESULT_ADDRESS, triangular_sum_program


class ProgramTest(unittest.TestCase):
    def test_triangular_sum_of_five(self):
        cpu = CPU()
        cpu.load(triangular_sum_program(5))

        cpu.run()

        self.assertEqual(cpu.memory[RESULT_ADDRESS], 15)
        self.assertEqual(cpu.output, [15])
        self.assertEqual(cpu.registers[0], 0)

    def test_zero_input_finishes_without_underflow_loop(self):
        cpu = CPU()
        cpu.load(triangular_sum_program(0))

        cpu.run()

        self.assertEqual(cpu.memory[RESULT_ADDRESS], 0)
        self.assertEqual(cpu.output, [0])

    def test_result_follows_eight_bit_overflow(self):
        cpu = CPU()
        cpu.load(triangular_sum_program(23))

        cpu.run()

        self.assertEqual(cpu.memory[RESULT_ADDRESS], sum(range(1, 24)) & 0xFF)


if __name__ == "__main__":
    unittest.main()
