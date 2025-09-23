# Zero-Clause BSD
#
# Copyright (c) 2020-2025, Fabio Jun Takada Chino
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
# REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY
# AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
# INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
# LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR
# OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
# PERFORMANCE OF THIS SOFTWARE.
import unittest
from gs1 import *


class GS1Test(unittest.TestCase):

    def test_compute_check_digit_ref(self):
        self.assertEqual(0, compute_check_digit_ref('1234567'))
        self.assertEqual(5, compute_check_digit_ref('6543210'))
        self.assertEqual(7, compute_check_digit_ref('1000000'))
        self.assertEqual(9, compute_check_digit_ref('0100000'))

        self.assertEqual(2, compute_check_digit_ref('12345678901'))
        self.assertEqual(5, compute_check_digit_ref('01234567890'))
        self.assertEqual(7, compute_check_digit_ref('10000000000'))
        self.assertEqual(9, compute_check_digit_ref('01000000000'))

    def test_compute_check_digit_bitwise(self):
        self.assertEqual(0, compute_check_digit_bitwise('1234567'))
        self.assertEqual(2, compute_check_digit_bitwise('12345678901'))
