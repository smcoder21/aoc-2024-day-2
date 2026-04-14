#!/usr/bin/env python3
"""Advent of Code 2024 Day 2 — Red-Nosed Reports."""

from __future__ import annotations

import argparse
from pathlib import Path


def is_safe_original(levels: list[int]) -> bool:
    if len(levels) < 2:
        return True
    inc = levels[1] > levels[0]
    dec = levels[1] < levels[0]
    if not (inc or dec):
        return False
    if not 1 <= abs(levels[1] - levels[0]) <= 3:
        return False
    for i in range(1, len(levels) - 1):
        if inc and not (levels[i + 1] > levels[i]):
            return False
        if dec and not (levels[i + 1] < levels[i]):
            return False
        d = abs(levels[i + 1] - levels[i])
        if not 1 <= d <= 3:
            return False
    return True


def is_safe_with_dampener(levels: list[int]) -> bool:
    if is_safe_original(levels):
        return True
    for i in range(len(levels)):
        if is_safe_original(levels[:i] + levels[i + 1 :]):
            return True
    return False


def parse_lines(text: str) -> list[list[int]]:
    rows: list[list[int]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        rows.append([int(x) for x in line.split()])
    return rows


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent / "input.txt",
        help="puzzle input (default: ./input.txt)",
    )
    args = p.parse_args()

    data = parse_lines(args.input.read_text())
    part1 = sum(1 for r in data if is_safe_original(r))
    part2 = sum(1 for r in data if is_safe_with_dampener(r))
    print(part1)
    print(part2)


if __name__ == "__main__":
    main()
