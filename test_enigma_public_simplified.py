"""Public student tests for the simplified, text-based Enigma simulator.

All rotor ring settings are fixed at A.  No third-party packages required.

Put this file next to enigma_starter_simplified.py and run:

    python -m unittest -v test_enigma_public_simplified.py

Tests intentionally import the STUDENT STARTER module, not the instructor
solution.  Tests will fail (usually with NotImplementedError) until the
corresponding TODOs in the starter file are completed.

These are development tests, not a complete assessment test suite.  Students
should also write their own tests for error handling and unusual inputs.
"""

import unittest

from enigma_starter_simplified import (
    ALPHABET,
    REFLECTOR_B,
    Plugboard,
    Reflector,
    Rotor,
    make_machine,
)


ROTOR_I = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"


class TestEnigmaPublic(unittest.TestCase):
    """Small, readable tests covering the project's main learning goals."""

    def test_01_plugboard_pairs_are_reciprocal(self):
        """TODO 1: Paired letters swap both ways; other letters stay put."""
        board = Plugboard(("AB", "CD"))
        self.assertEqual(board.swap(0), 1)   # A -> B
        self.assertEqual(board.swap(1), 0)   # B -> A
        self.assertEqual(board.swap(2), 3)   # C -> D
        self.assertEqual(board.swap(3), 2)   # D -> C
        self.assertEqual(board.swap(4), 4)   # E is not connected
        self.assertEqual(board.pairs, ("AB", "CD"))

    def test_02_rotor_i_at_a_forward_and_backward(self):
        """TODOs 2, 4: Historical wiring at position A (rings fixed at A)."""
        rotor = Rotor("I", ROTOR_I, notch="Q", position="A")
        self.assertEqual(rotor.position, "A")
        self.assertEqual(ALPHABET[rotor.forward(0)], "E")   # A -> E
        self.assertEqual(ALPHABET[rotor.forward(1)], "K")   # B -> K
        self.assertEqual(ALPHABET[rotor.backward(4)], "A")  # E -> A

    def test_03_rotor_position_changes_the_mapping(self):
        """TODOs 2, 4: At position B, Rotor I maps external A to J."""
        rotor = Rotor("I", ROTOR_I, notch="Q", position="B")
        self.assertEqual(ALPHABET[rotor.forward(0)], "J")

    def test_04_rotor_forward_backward_are_inverses(self):
        """TODO 4: Check the inverse property at a few positions."""
        rotor = Rotor("I", ROTOR_I, notch="Q")
        for position in ("A", "D", "Z"):
            rotor.position = position
            for signal in range(26):
                with self.subTest(position=position, letter=ALPHABET[signal]):
                    self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_05_reflector_b_is_reciprocal(self):
        """TODO 5: Reflector B connects A <-> Y, with no self-mappings."""
        reflector = Reflector(REFLECTOR_B)
        self.assertEqual(ALPHABET[reflector.reflect(0)], "Y")
        self.assertEqual(ALPHABET[reflector.reflect(24)], "A")
        for signal in range(26):
            with self.subTest(letter=ALPHABET[signal]):
                self.assertNotEqual(reflector.reflect(signal), signal)
                self.assertEqual(reflector.reflect(reflector.reflect(signal)), signal)

    def test_06_right_rotor_steps_and_wraps(self):
        """TODOs 3, 7: The right rotor moves before every encrypted letter."""
        machine = make_machine(positions="AAZ")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "AAA")  # Right: Z -> A
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "AAB")

    def test_07_middle_rotor_double_steps(self):
        """TODO 7: Trace the historical ADU -> ADV -> AEW -> BFX sequence."""
        machine = make_machine(positions="ADU")
        for expected in ("ADV", "AEW", "BFX"):
            machine.encipher_letter("A")
            self.assertEqual(machine.positions, expected)

    def test_08_historical_encryption_example(self):
        """TODO 8: Rotors I-II-III, reflector B, AAA, no plugboard pairs."""
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")

    def test_09_decryption_with_fresh_identical_settings(self):
        """TODO 8: The same process decrypts when the machine is reset."""
        options = dict(positions="AAA", pairs=("AB", "CD"))
        plaintext = "HELLO WORLD"
        ciphertext = make_machine(**options).process_text(plaintext)
        recovered = make_machine(**options).process_text(ciphertext)
        self.assertEqual(recovered, "HELLOWORLD")


if __name__ == "__main__":
    unittest.main()
