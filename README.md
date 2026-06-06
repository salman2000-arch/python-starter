# Python Starter Project

A simple calculator project to get back into Python coding.

## How to run

```
python main.py
```

## Features

### Arithmetic
Enter one of: `add`, `subtract`, `multiply`, `divide` — then provide two numbers.

```
Enter operation: multiply
Enter first number: 6
Enter second number: 7

Calculated: 42.0
```

### Trigonometry
Enter one of: `sin`, `cos`, `tan` — then provide an angle in degrees.

```
Enter operation: sin
Enter angle in degrees: 30

Calculated: 0.49999999999999994
```

### Inverse Transformation
After every calculation you can optionally transform the result before it is displayed:

| Option | Effect | Example |
|--------|--------|---------|
| `additive` | Negates the result (`x → -x`) | `11 → -11` |
| `multiplicative` | Takes the reciprocal (`x → 1/x`) | `4 → 0.25` |
| Enter / anything else | Skips — result is unchanged | |

```
Calculated: 42.0
Apply inverse? Options: additive, multiplicative, none
Enter inverse (or press Enter to skip): multiplicative

Result: 0.023809523809523808
```

## What it covers

- Functions and modules (`math`)
- User input and type conversion
- Conditionals (`if/elif/else`)
- Basic arithmetic
- Trigonometry (degrees → radians conversion)
- Additive and multiplicative inverses
