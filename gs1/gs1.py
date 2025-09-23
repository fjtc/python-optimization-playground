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
import timeit


def compute_check_digit_ref(value: str) -> int:
    """
    Naive reference implementation of the GS1 checkdigit computation.
    """
    multiplier = len(value) & 0x1 == 0
    total = 0
    for d in value:
        v = int(d)
        if multiplier:
            total += v
        else:
            total += (v * 3)
        multiplier = not multiplier
    return (10 - (total % 10)) % 10


def compute_check_digit_ref_2(value: str) -> int:
    """
    Naive reference implementation of the GS1 checkdigit computation.
    """
    multiplier = len(value) & 0x1 == 0
    total = 0
    total3 = 0
    for d in value:
        v = int(d)
        if multiplier:
            total += v
        else:
            total3 += v
        multiplier = not multiplier
    total = total + total3 * 3
    return (10 - (total % 10)) % 10


def compute_check_digit_ref_3(value: str) -> int:
    """
    Naive reference implementation of the GS1 checkdigit computation.
    """
    multiplier = len(value) & 0x1 == 0
    total = 0
    for d in value:
        v = int(d)
        total += v if multiplier else v*3
        multiplier = not multiplier
    return (10 - (total % 10)) % 10


def compute_check_digit_bitwise(value: str) -> int:
    """
    Compute the value of the GS1 check digit for the given value. This variant
    uses bitwise operations in order to avoid branches as much as possible.

    It cannot process values with more than 14562. This is a port of the original
    version I wrote in Rust a few years ago that is way faster than the naive 
    version. It is probably not as fast in Python because it uses more 
    operations and cache prediction is completely irrelevant.
    """
    l = len(value)
    sum_sel_mask = 0 - (l & 0x1)
    total = 0
    for d in value:
        v = int(d)
        total += (v << (0x10 & sum_sel_mask))
        sum_sel_mask = ~sum_sel_mask
    total = (total & 0xFFFF) + ((total >> 0x10) & 0xFFFF)*3
    return (10 - (total % 10)) % 10


def compute_check_digit_bitwise_v2(value: str) -> int:
    l = len(value)
    sum_sel_mask = 0 - (l & 0x1)
    total = 0
    for d in value:
        v = int(d)
        total += (v << (0x10 & sum_sel_mask))
        sum_sel_mask = ~sum_sel_mask
    total = (total & 0xFFFF) + (total >> 0x10)*3
    return (10 - (total % 10)) % 10


if __name__ == '__main__':
    print(timeit.timeit(lambda: compute_check_digit_ref(
        '12345678901'), number=1_000_000))
    print(timeit.timeit(lambda: compute_check_digit_ref_2(
        '12345678901'), number=1_000_000))
    print(timeit.timeit(lambda: compute_check_digit_ref_3(
        '12345678901'), number=1_000_000))
    print(timeit.timeit(lambda: compute_check_digit_bitwise(
        '12345678901'), number=1_000_000))
    print(timeit.timeit(lambda: compute_check_digit_bitwise_v2(
        '12345678901'), number=1_000_000))
