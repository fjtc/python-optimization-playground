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
import time
import uuid
import random
import timeit


def build_uuid_v7a(ts: int, rand_a: int, rand_b: int) -> uuid.UUID:
    bits = (ts & 0xFFFFFFFF_FFFF) << 4 | 0b0111
    bits = bits << 12 | (rand_a & 0xFFF)
    bits = bits << 2 | 0b10
    bits = bits << 62 | (rand_b & 0x3FFF_FFFFFFFFFFFF)
    return uuid.UUID(int=bits)


def build_uuid_v7b(ts: int, rand_a: int, rand_b: int) -> uuid.UUID:
    high = (ts & 0xFFFFFFFF_FFFF) << 4 | 0b0111
    high = high << 12 | (rand_a & 0xFFF)
    low = 0b10
    low = low << 62 | (rand_b & 0x3FFF_FFFFFFFFFFFF)
    bits = high << 64 | low
    return uuid.UUID(int=bits)


def build_uuid_v7c(ts: int, rand_a: int, rand_b: int) -> uuid.UUID:
    high = (ts & 0xFFFFFFFF_FFFF) << 4 | 0b0111
    high = high << 12 | (rand_a & 0xFFF)
    low = 0b10
    low = low << 62 | (rand_b & 0x3FFF_FFFFFFFFFFFF)
    return uuid.UUID(bytes=(high.to_bytes(8, byteorder='big') + low.to_bytes(8, byteorder='big')))


def build_uuid_v7d(ts: int, rand_a: int, rand_b: int) -> uuid.UUID:
    high = (ts & 0xFFFFFFFF_FFFF) << 16 | (rand_a & 0xFFF)
    low = (rand_b & 0x3FFF_FFFFFFFFFFFF)
    bits = high << 64 | low | 0x00000000_0000_7000_8000_000000000000
    return uuid.UUID(int=bits)


def build_uuid_v7e(ts: int, rand_a: int, rand_b: int) -> uuid.UUID:
    high = (ts & 0xFFFFFFFF_FFFF) << 16 | (rand_a & 0xFFF)
    low = (rand_b & 0x3FFF_FFFFFFFFFFFF)
    bits = ((high | 0x00000000_0000_7000) << 64 | (low | 0x8000_000000000000))
    return uuid.UUID(int=bits)


def uuid7():
    ts = int(time.time_ns() / 1_000_000)
    rand_a = random.getrandbits(12)
    rand_b = random.getrandbits(62)
    return build_uuid_v7d(ts, rand_a, rand_b)


if __name__ == '__main__':
    print(timeit.timeit(lambda: build_uuid_v7a(0, 0, 0), number=1_000_000))
    print(timeit.timeit(lambda: build_uuid_v7b(0, 0, 0), number=1_000_000))
    print(timeit.timeit(lambda: build_uuid_v7c(0, 0, 0), number=1_000_000))
    print(timeit.timeit(lambda: build_uuid_v7d(0, 0, 0), number=1_000_000))
    print(timeit.timeit(lambda: build_uuid_v7e(0, 0, 0), number=1_000_000))
