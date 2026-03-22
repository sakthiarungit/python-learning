# Project 1: Command-Line Calculator

A simple interactive calculator that runs in your terminal.

## What you'll learn

| Concept | Where to find it |
|---|---|
| Variables & data types | `a`, `b`, `choice`, `result` |
| Functions (`def`) | `add()`, `subtract()`, `get_number()`, etc. |
| User input (`input()`) | `get_number()`, `get_operation()` |
| Conditionals (`if/elif/else`) | `calculate()`, `divide()` |
| Loops (`while`) | main loop in `main()`, retry loop in `get_number()` |
| Error handling (`try/except`) | `get_number()` catches `ValueError` |
| f-strings | `print(f"  {a} {symbol} {b} = {result}")` |

## How to run

```bash
cd 01_calculator
python calculator.py
```

## Example session

```
========================================
      Simple Python Calculator
========================================
Enter first number:  10
Enter second number: 3

Operations:
  1. Add      (+)
  2. Subtract (-)
  3. Multiply (*)
  4. Divide   (/)

Choose an operation (1/2/3/4): 4

  10.0 / 3.0 = 3.3333333333333335

Calculate again? (yes/no): no

Goodbye!
```

## Exercises to try

1. Add a **modulo** operation (`%`) that returns the remainder of division
2. Add a **power** operation (`**`) — e.g., `2 ** 8 = 256`
3. Keep a **history** of all calculations in a list and print it at the end
4. Add a **square root** option using Python's `math` module (`import math`)
