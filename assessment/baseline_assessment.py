"""
Interactive Baseline Assessment — Domain 2: Software Development & Cloud Technologies
Challenge #28: Engage / Student Developer Programs (Microsoft)

Evaluates variables/data types/IO, conditionals & loops, logical thinking,
problem-solving fundamentals, and debugging fundamentals.
Saves genuine results to results/baseline_result.json.
"""

from datetime import datetime
import json
from pathlib import Path

QUESTIONS = [
    # Section A: Variables, Data Types & I/O
    {
        "id": "Q1",
        "section": "Variables, Data Types & Input/Output",
        "question": "Which statement correctly converts the string '42' into an integer in Python?",
        "options": {"A": "str('42')", "B": "int('42')", "C": "float('42')", "D": "bool('42')"},
        "answer": "B",
        "explanation": "int('42') converts the numeric string to integer 42.",
    },
    {
        "id": "Q2",
        "section": "Variables, Data Types & Input/Output",
        "question": "Which statement stores a Boolean value in Python?",
        "options": {"A": "is_ready = 'True'", "B": "is_ready = True", "C": "is_ready = 1.0", "D": "is_ready = 'yes'"},
        "answer": "B",
        "explanation": "True (without quotes, capitalized) is a bool literal.",
    },
    {
        "id": "Q3",
        "section": "Variables, Data Types & Input/Output",
        "question": "What does `print('Age:', 19)` output?",
        "options": {"A": "Age:19", "B": "Age: 19", "C": "TypeError", "D": "'Age:', 19"},
        "answer": "B",
        "explanation": "print() separates multiple arguments with a single space by default.",
    },
    # Section B: Conditions and Loops
    {
        "id": "Q4",
        "section": "Conditions and Loops",
        "question": "For score=74: if >=80 Distinction, elif >=60 First Class, else Pass. What prints?",
        "options": {"A": "Distinction", "B": "First Class", "C": "Pass", "D": "Nothing"},
        "answer": "B",
        "explanation": "74 is less than 80 but >= 60, so 'First Class' prints.",
    },
    {
        "id": "Q5",
        "section": "Conditions and Loops",
        "question": "What prints from: `n=3; while n>0: print(n, end=' '); n-=1`?",
        "options": {"A": "3 2 1 ", "B": "3 2 1 0 ", "C": "1 2 3 ", "D": "Infinite loop"},
        "answer": "A",
        "explanation": "The loop prints 3, 2, 1 and stops when n reaches 0.",
    },
    {
        "id": "Q6",
        "section": "Conditions and Loops",
        "question": "Which keyword skips the rest of the current iteration and moves to the next?",
        "options": {"A": "stop", "B": "break", "C": "continue", "D": "pass"},
        "answer": "C",
        "explanation": "continue jumps directly to the next loop iteration.",
    },
    # Section C: Logical Thinking
    {
        "id": "Q7",
        "section": "Logical Thinking",
        "question": "All developers on a team use Git. Priya is a developer on the team. What must be true?",
        "options": {
            "A": "Everyone using Git is on the team",
            "B": "Priya uses Git",
            "C": "Priya only writes Python",
            "D": "No one else uses Git",
        },
        "answer": "B",
        "explanation": "Universal statement applied to a member implies Priya uses Git.",
    },
    {
        "id": "Q8",
        "section": "Logical Thinking",
        "question": "Which condition checks if `year` is even AND divisible by 5?",
        "options": {
            "A": "year % 2 == 0 or year % 5 == 0",
            "B": "year % 2 == 0 and year % 5 == 0",
            "C": "year // 2 == 0 and year // 5 == 0",
            "D": "year != 2 and year != 5",
        },
        "answer": "B",
        "explanation": "Both remainder checks must equal 0 simultaneously using `and`.",
    },
    {
        "id": "Q9",
        "section": "Logical Thinking",
        "question": "Which sequence follows 'multiply by 2, then add 1' starting from 1?",
        "options": {"A": "1, 2, 4, 8, 16", "B": "1, 3, 7, 15, 31", "C": "1, 3, 5, 7, 9", "D": "1, 2, 5, 10, 17"},
        "answer": "B",
        "explanation": "1->3->7->15->31.",
    },
    # Section D: Problem-Solving Fundamentals
    {
        "id": "Q10",
        "section": "Problem-Solving Fundamentals",
        "question": "What is the BEST first step before coding a new software problem?",
        "options": {
            "A": "Copy code immediately",
            "B": "Understand inputs, outputs, constraints, and break into steps",
            "C": "Style the UI first",
            "D": "Skip testing",
        },
        "answer": "B",
        "explanation": "Clear problem decomposition prevents wasted effort and logic bugs.",
    },
    {
        "id": "Q11",
        "section": "Problem-Solving Fundamentals",
        "question": "Which sequence correctly swaps variables `a` and `b` using `temp`?",
        "options": {
            "A": "a = b; b = a; temp = a",
            "B": "temp = a; a = b; b = temp",
            "C": "temp = a; b = temp; a = b",
            "D": "a = temp; temp = b; b = a",
        },
        "answer": "B",
        "explanation": "Saving `a` in `temp` prevents overwriting it before assigning to `b`.",
    },
    {
        "id": "Q12",
        "section": "Problem-Solving Fundamentals",
        "question": "Which input is an edge case for a function `is_positive(n)`?",
        "options": {"A": "n = 10", "B": "n = 0", "C": "n = 25", "D": "n = 100"},
        "answer": "B",
        "explanation": "Zero sits right on the boundary between positive and negative numbers.",
    },
    # Section E: Debugging Fundamentals
    {
        "id": "Q13",
        "section": "Debugging Fundamentals",
        "question": "Which error occurs if you write `if x = 5:` instead of `if x == 5:` in Python?",
        "options": {"A": "ZeroDivisionError", "B": "SyntaxError", "C": "KeyError", "D": "FileNotFoundError"},
        "answer": "B",
        "explanation": "`=` is assignment, not comparison (`==`), which causes a SyntaxError.",
    },
    {
        "id": "Q14",
        "section": "Debugging Fundamentals",
        "question": "Forgetting `count += 1` inside `while count < 5:` causes what kind of bug?",
        "options": {"A": "Logic bug (infinite loop)", "B": "Import error", "C": "Hardware fault", "D": "Network timeout"},
        "answer": "A",
        "explanation": "The loop condition never becomes False, so the loop runs indefinitely.",
    },
    {
        "id": "Q15",
        "section": "Debugging Fundamentals",
        "question": "What is the most helpful first action when Python crashes with a traceback?",
        "options": {
            "A": "Delete the file",
            "B": "Read the error message and line number in the traceback",
            "C": "Re-run unchanged",
            "D": "Rename the file",
        },
        "answer": "B",
        "explanation": "Tracebacks tell you the exact error type, message, file, and line.",
    },
]


def interpret_level(score: int, total: int) -> str:
    pct = (score / total) * 100 if total else 0
    if pct >= 85:
        return "Strong baseline readiness"
    if pct >= 60:
        return "Moderate baseline readiness"
    if pct >= 33:
        return "Developing baseline"
    return "Beginner baseline"


def run_assessment() -> None:
    print("=" * 68)
    print("  DOMAIN 2 BASELINE ASSESSMENT — Microsoft Engage (#28)")
    print("  15 Questions | 1 Mark Each | Answers: A / B / C / D")
    print("=" * 68)

    student_name = input("\nEnter your name (for result record): ").strip() or "Unknown"
    responses = []
    section_scores: dict[str, list[int]] = {}

    for q in QUESTIONS:
        print(f"\n[{q['id']}] ({q['section']})\n{q['question']}")
        for key, text in q["options"].items():
            print(f"  {key}) {text}")
        while True:
            ans = input("Your answer (A/B/C/D): ").strip().upper()
            if ans in {"A", "B", "C", "D"}:
                break
            print("Please enter A, B, C, or D.")
        correct = ans == q["answer"]
        sec = section_scores.setdefault(q["section"], [0, 0])
        sec[1] += 1
        if correct:
            sec[0] += 1
        responses.append({
            "id": q["id"],
            "section": q["section"],
            "user_answer": ans,
            "correct_answer": q["answer"],
            "is_correct": correct,
            "explanation": q["explanation"],
        })

    total_score = sum(v[0] for v in section_scores.values())
    total_max = sum(v[1] for v in section_scores.values())
    pct = round((total_score / total_max) * 100, 1)
    level = interpret_level(total_score, total_max)

    strengths = [s for s, (sc, mx) in section_scores.items() if sc / mx >= 0.67]
    improvements = [s for s, (sc, mx) in section_scores.items() if sc / mx < 0.67]

    results_dir = Path(__file__).resolve().parent.parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "challenge": "#28 – Engage / Student Developer Programs (Microsoft)",
        "domain": "Domain 2 – Software Development & Cloud Technologies",
        "student_name": student_name,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "total_score": total_score,
        "max_score": total_max,
        "percentage": pct,
        "readiness_level": level,
        "section_scores": {s: {"score": sc, "max": mx} for s, (sc, mx) in section_scores.items()},
        "strengths": strengths,
        "areas_for_improvement": improvements,
        "responses": responses,
    }
    json_path = results_dir / "baseline_result.json"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("\n" + "=" * 68)
    print(f"  RESULT: {total_score}/{total_max} ({pct}%) — {level}")
    print("=" * 68)
    for s, (sc, mx) in section_scores.items():
        print(f"  - {s}: {sc}/{mx}")
    print(f"\nSaved genuine result to: {json_path}")


if __name__ == "__main__":
    run_assessment()
