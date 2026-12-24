#!/usr/bin/env python3
"""tipsha: each share of a restaurant bill with tip."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: bill, tip_percent, people."""
    return round(a*(1+b/100)/c,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: tipsha.py bill tip_percent people")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "per person")
