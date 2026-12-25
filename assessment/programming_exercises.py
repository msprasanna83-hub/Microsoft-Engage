"""
Week 1 Programming & Debugging Exercises
Domain 2: Software Development & Cloud Technologies | Challenge #28: Microsoft Engage

Covers Optional Daily Guidance (Days 3–4):
- Variables, data types, and formatted output
- Five conditional and loop exercises with automated self-checks
- One debugging verification example
"""


def ex1_number_sign(n: int) -> str:
    """Classify an integer as Positive, Negative, or Zero (handles boundary 0)."""
    if n > 0:
        return "Positive"
    if n < 0:
        return "Negative"
    return "Zero"


def ex2_is_leap_year(year: int) -> bool:
    """Return True if year is a Gregorian leap year."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def ex3_factorial(n: int) -> int:
    """Compute n! using a for loop for non-negative integer n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def ex4_fizzbuzz_list(limit: int) -> list[str]:
    """Return FizzBuzz tokens from 1 to limit."""
    out = []
    for i in range(1, limit + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


def ex5_reverse_string_loop(text: str) -> str:
    """Reverse a string iteratively using a loop (no slicing shortcut)."""
    reversed_chars = []
    idx = len(text) - 1
    while idx >= 0:
        reversed_chars.append(text[idx])
        idx -= 1
    return "".join(reversed_chars)


def debug_demo_fixed_average(nums: list[float]) -> float:
    """
    Debugging Example:
    Buggy version used `sum(nums) / len(nums)` without checking empty input,
    or used integer floor division `//`. Fixed version guards empty input
    and uses floating-point division `/`.
    """
    if not nums:
        return 0.0
    return round(sum(nums) / len(nums), 2)


def run_checks() -> None:
    print("=== Week 1 Programming & Debugging Exercises (Self-Checks) ===")
    checks = [
        ("Ex1 Sign (12)", ex1_number_sign(12), "Positive"),
        ("Ex1 Sign (-5)", ex1_number_sign(-5), "Negative"),
        ("Ex1 Sign (0 - edge case)", ex1_number_sign(0), "Zero"),
        ("Ex2 Leap Year (2024)", ex2_is_leap_year(2024), True),
        ("Ex2 Leap Year (1900)", ex2_is_leap_year(1900), False),
        ("Ex2 Leap Year (2000)", ex2_is_leap_year(2000), True),
        ("Ex3 Factorial (5)", ex3_factorial(5), 120),
        ("Ex4 FizzBuzz (1..5)", ex4_fizzbuzz_list(5), ["1", "2", "Fizz", "4", "Buzz"]),
        ("Ex5 Reverse ('Engage')", ex5_reverse_string_loop("Engage"), "egagnE"),
        ("Debug Fixed Avg ([3,4,6])", debug_demo_fixed_average([3, 4, 6]), 4.33),
        ("Debug Fixed Avg ([])", debug_demo_fixed_average([]), 0.0),
    ]

    passed = 0
    for name, actual, expected in checks:
        ok = actual == expected
        if ok:
            passed += 1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name:28s} -> output={actual!r}")

    print(f"\nSummary: {passed}/{len(checks)} exercise checks passed.")


if __name__ == "__main__":
    run_checks()
