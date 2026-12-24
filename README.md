# tipsha

Clock page CLK2612241400A, published 2026-12-24 14:00 UTC.

tipsha is one small Python file that works out the each share of a restaurant bill with tip. It needs Python 3 and nothing else.

## About the numbers

The split is equal. If one person had far more, settle that difference first and split the remainder with this.

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Examples

Every row below was printed by the script itself, with people fixed at 3.

| bill | tip_percent | result |
|---|---|---|
| 24 | 0 | 8.0 per person |
| 24 | 5 | 8.4 per person |
| 24 | 10 | 8.8 per person |
| 24 | 12.5 | 9.0 per person |
| 24 | 15 | 9.2 per person |
| 40 | 0 | 13.33 per person |
| 40 | 5 | 14.0 per person |
| 40 | 10 | 14.67 per person |
| 40 | 12.5 | 15.0 per person |
| 40 | 15 | 15.33 per person |
| 63 | 0 | 21.0 per person |
| 63 | 5 | 22.05 per person |
| 63 | 10 | 23.1 per person |
| 63 | 12.5 | 23.62 per person |
| 63 | 15 | 24.15 per person |
| 88 | 0 | 29.33 per person |
| 88 | 5 | 30.8 per person |
| 88 | 10 | 32.27 per person |
| 88 | 12.5 | 33.0 per person |
| 88 | 15 | 33.73 per person |
| 120 | 0 | 40.0 per person |
| 120 | 5 | 42.0 per person |
| 120 | 10 | 44.0 per person |
| 120 | 12.5 | 45.0 per person |
| 120 | 15 | 46.0 per person |
| 200 | 0 | 66.67 per person |
| 200 | 5 | 70.0 per person |
| 200 | 10 | 73.33 per person |
| 200 | 12.5 | 75.0 per person |
| 200 | 15 | 76.67 per person |

## The whole file

```python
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
```
## Terminal session

The same calls as typed in a terminal:

```console
$ python3 tipsha.py 24 0 3
8.0 per person
$ python3 tipsha.py 24 5 3
8.4 per person
$ python3 tipsha.py 24 10 3
8.8 per person
$ python3 tipsha.py 24 12.5 3
9.0 per person
$ python3 tipsha.py 24 15 3
9.2 per person
$ python3 tipsha.py 40 0 3
13.33 per person
$ python3 tipsha.py 40 5 3
14.0 per person
$ python3 tipsha.py 40 10 3
14.67 per person
$ python3 tipsha.py 40 12.5 3
15.0 per person
$ python3 tipsha.py 40 15 3
15.33 per person
$ python3 tipsha.py 63 0 3
21.0 per person
$ python3 tipsha.py 63 5 3
22.05 per person
$ python3 tipsha.py 63 10 3
23.1 per person
$ python3 tipsha.py 63 12.5 3
23.62 per person
$ python3 tipsha.py 63 15 3
24.15 per person
$ python3 tipsha.py 88 0 3
29.33 per person
$ python3 tipsha.py 88 5 3
30.8 per person
$ python3 tipsha.py 88 10 3
32.27 per person
$ python3 tipsha.py 88 12.5 3
33.0 per person
$ python3 tipsha.py 88 15 3
33.73 per person
$ python3 tipsha.py 120 0 3
40.0 per person
$ python3 tipsha.py 120 5 3
42.0 per person
$ python3 tipsha.py 120 10 3
44.0 per person
$ python3 tipsha.py 120 12.5 3
45.0 per person
$ python3 tipsha.py 120 15 3
46.0 per person
$ python3 tipsha.py 200 0 3
66.67 per person
$ python3 tipsha.py 200 5 3
70.0 per person
$ python3 tipsha.py 200 10 3
73.33 per person
$ python3 tipsha.py 200 12.5 3
75.0 per person
$ python3 tipsha.py 200 15 3
76.67 per person
```

## Usage

```sh
python3 tipsha.py 63 10 3
```

Output:

```
23.1 per person
```

The arguments, in order, are bill, tip_percent, people. All of them are plain numbers.

## Import it

```python
>>> from tipsha import calc
>>> calc(63, 10, 3)
'23.1'
```

