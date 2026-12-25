# Baseline Assessment Results — Challenge #28: Engage / Student Developer Programs (Microsoft)

**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Challenge:** #28 – Engage / Student Developer Programs (Microsoft)  
**Student Name:** Prasanna M S (`7376252AL187`)  
**Week:** Week 1 (Days 1–5)  
**Assessment Status:** `COMPLETED` *(Genuine student responses evaluated by `assessment/baseline_assessment.py`)*  
**Assessment Date:** `2026-12-25` (`2026-12-25T21:23:32`)  
**Raw Result File:** `results/baseline_result.json`

---

## 1. Evaluation Methodology

The baseline assessment evaluates **15 beginner-friendly questions (1 mark each, total = 15 marks)** across five core programming areas. Each question was answered directly by the student and graded objectively by `assessment/baseline_assessment.py` against the answer key.

### Score Interpretation Rubric
- **13–15 (85%–100%):** Strong baseline readiness — ready for arrays, functions, and debugging labs in Week 2.
- **9–12 (60%–84%):** Moderate baseline readiness — solid foundation with targeted revision areas.
- **5–8 (33%–59%):** Developing baseline — strengthen core logic, control flow, and debugging habits.
- **0–4 (0%–32%):** Beginner baseline — focus on daily programming fundamentals before moving ahead.

---

## 2. Recorded Baseline Scores

| Section | Topic | Score | Max | Percentage | Status |
|---|---|---:|---:|---:|---|
| A | Variables, Data Types & Input/Output | 3 | 3 | 100.0% | Completed |
| B | Conditions and Loops | 3 | 3 | 100.0% | Completed |
| C | Logical Thinking | 3 | 3 | 100.0% | Completed |
| D | Problem-Solving Fundamentals | 2 | 3 | 66.7% | Completed |
| E | Debugging Fundamentals | 2 | 3 | 66.7% | Completed |
| **Total** | | **13** | **15** | **86.7%** | **Strong baseline readiness** |

---

## 3. Question-Level Response Review

| Q | Section | Your Answer | Correct Answer | Result | Review Note |
|---|---|---:|---:|---|---|
| Q1 | Variables, Data Types & I/O | B | B | Correct | `int("42")` converts string to integer. |
| Q2 | Variables, Data Types & I/O | B | B | Correct | `True` (capitalized, unquoted) is a Boolean literal. |
| Q3 | Variables, Data Types & I/O | B | B | Correct | `print("Age:", 19)` outputs `Age: 19`. |
| Q4 | Conditions and Loops | B | B | Correct | `74` triggers `elif score >= 60` → `First Class`. |
| Q5 | Conditions and Loops | A | A | Correct | Prints `3 2 1 ` and stops when `n` reaches `0`. |
| Q6 | Conditions and Loops | C | C | Correct | `continue` skips to the next iteration. |
| Q7 | Logical Thinking | B | B | Correct | Since Priya is on the team, Priya uses Git. |
| Q8 | Logical Thinking | B | B | Correct | Both conditions must hold with `and`. |
| Q9 | Logical Thinking | B | B | Correct | `1 → 3 → 7 → 15 → 31`. |
| Q10 | Problem-Solving Fundamentals | B | B | Correct | Understand inputs, outputs, and constraints first. |
| Q11 | Problem-Solving Fundamentals | B | B | Correct | `temp = a; a = b; b = temp` swaps cleanly. |
| Q12 | Problem-Solving Fundamentals | A | B | **Missed** | An **edge case** sits on a boundary: `n = 0` separates positive and negative numbers (unlike ordinary `n = 10`). |
| Q13 | Debugging Fundamentals | B | B | Correct | Using `=` inside `if` raises a `SyntaxError`. |
| Q14 | Debugging Fundamentals | C | A | **Missed** | Forgetting `count += 1` inside `while count < 5:` is a **logic bug causing an infinite loop**, not a hardware failure. |
| Q15 | Debugging Fundamentals | B | B | Correct | Read the error type/message and line number in the traceback first. |

---

## 4. Strengths

- **Variables, Data Types & Input/Output (3/3 — 100%):** Solid understanding of type conversion, Booleans, and `print()`.
- **Conditions and Loops (3/3 — 100%):** Accurate tracing of `if/elif/else`, `while`, and `continue`.
- **Logical Thinking (3/3 — 100%):** Strong deductive and rule-based reasoning.

## 5. Areas for Improvement

- **Identifying Edge Cases (Q12):** Practice testing boundary values (`0`, negative numbers, empty lists/strings) in addition to normal inputs like `10`.
- **Classifying Loop Logic Bugs (Q14):** Distinguish software logic bugs (like missing a loop counter update, causing an infinite loop) from hardware faults.

## 6. Week 1 Practice Exercise Verification

`assessment/programming_exercises.py` executed cleanly with **11/11 automated self-checks passed** (including boundary case `n = 0`, leap-year rules, FizzBuzz, iterative string reversal, and empty-list average debugging check). Genuine output screenshots are saved in `screenshots/`.

## 7. Next Week's Focus (Week 2 — Preview Only)

Week 2 mandatory task (handbook p. 29): **Submit solutions with explanations** (arrays/lists, strings, functions, reusable modules, problem-solving, and debugging deliberately broken code).
