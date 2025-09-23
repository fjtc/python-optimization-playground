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
from uuidv7 import *
import uuid


class UUID7Test(unittest.TestCase):

    def test_build_uuid_v7a(self):
        self.assertEqual(
            uuid.UUID(int=0x00000000_0000_7000_8000_000000000000),
            build_uuid_v7a(0, 0, 0))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7a(0xFFFFFFFF_FFFF, 0xFFF, 0x3FFF_FFFFFFFFFFFF))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7a(0x1FFFFFFFF_FFFF, 0x1FFF, 0x7FFF_FFFFFFFFFFFF))

    def test_build_uuid_v7b(self):
        self.assertEqual(
            uuid.UUID(int=0x00000000_0000_7000_8000_000000000000),
            build_uuid_v7b(0, 0, 0))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7b(0xFFFFFFFF_FFFF, 0xFFF, 0x3FFF_FFFFFFFFFFFF))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7b(0x1FFFFFFFF_FFFF, 0x1FFF, 0x7FFF_FFFFFFFFFFFF))

    def test_build_uuid_v7c(self):
        self.assertEqual(
            uuid.UUID(int=0x00000000_0000_7000_8000_000000000000),
            build_uuid_v7c(0, 0, 0))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7c(0xFFFFFFFF_FFFF, 0xFFF, 0x3FFF_FFFFFFFFFFFF))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7c(0x1FFFFFFFF_FFFF, 0x1FFF, 0x7FFF_FFFFFFFFFFFF))

    def test_build_uuid_v7d(self):
        self.assertEqual(
            uuid.UUID(int=0x00000000_0000_7000_8000_000000000000),
            build_uuid_v7d(0, 0, 0))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7d(0xFFFFFFFF_FFFF, 0xFFF, 0x3FFF_FFFFFFFFFFFF))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7d(0x1FFFFFFFF_FFFF, 0x1FFF, 0x7FFF_FFFFFFFFFFFF))

    def test_build_uuid_v7e(self):
        self.assertEqual(
            uuid.UUID(int=0x00000000_0000_7000_8000_000000000000),
            build_uuid_v7e(0, 0, 0))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7e(0xFFFFFFFF_FFFF, 0xFFF, 0x3FFF_FFFFFFFFFFFF))
        self.assertEqual(
            uuid.UUID(int=0xffffffff_ffff_7fff_bfff_ffffffffffff),
            build_uuid_v7e(0x1FFFFFFFF_FFFF, 0x1FFF, 0x7FFF_FFFFFFFFFFFF))

    def test_uuid7(self):
        v1 = uuid7()
        v2 = uuid7()
        self.assertEqual(
            0x00000000_0000_7000_8000_000000000000,
            v1.int & 0x00000000_0000_F000_C000_000000000000)
        self.assertEqual(
            0x00000000_0000_7000_8000_000000000000,
            v2.int & 0x00000000_0000_F000_C000_000000000000)
        self.assertLessEqual((v2.int >> (80)) - (v1.int >> (80)), 5)
        self.assertNotEqual(
            v1.int & 0xfff_3fff_ffffffffffff,
            v2.int & 0xfff_3fff_ffffffffffff)
        # Count the number of distinct bits
        x = (v1.int & 0xfff_3fff_ffffffffffff) ^ (
            v2.int & 0xfff_3fff_ffffffffffff)
        count = 0
        while x:
            count += x & 0x1
            x = x >> 1
        # Not a real entropy estimation but I hope it will differ from at least
        # 10 bits and at most 74 bits
        self.assertTrue(10 < count <= (74))
