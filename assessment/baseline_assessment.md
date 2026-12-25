# Baseline Assessment — Microsoft Engage / Student Developer Programs (Challenge #28)

**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Instructions:** Choose **one** option (A, B, C, or D) for each question. Answer honestly without looking up solutions so the result reflects your genuine starting point. Or run interactively:

```bash
python assessment/baseline_assessment.py
```

---

## Section A: Variables, Data Types & Input/Output (3 Marks)

**Q1.** Which statement correctly converts user input text `"42"` into an integer in Python?  
- A) `str("42")`  
- B) `int("42")`  
- C) `float("42")`  
- D) `bool("42")`  

**Q2.** Which of the following stores a Boolean value in Python?  
- A) `is_ready = "True"`  
- B) `is_ready = True`  
- C) `is_ready = 1.0`  
- D) `is_ready = 'yes'`  

**Q3.** What will `print("Age:", 19)` output?  
- A) `Age:19`  
- B) `Age: 19`  
- C) `TypeError`  
- D) `"Age:", 19`  

---

## Section B: Conditions and Loops (3 Marks)

**Q4.** What does this code print?
```python
score = 74
if score >= 80:
    print("Distinction")
elif score >= 60:
    print("First Class")
else:
    print("Pass")
```
- A) `Distinction`  
- B) `First Class`  
- C) `Pass`  
- D) Nothing  

**Q5.** What is printed by the following `while` loop?
```python
n = 3
while n > 0:
    print(n, end=" ")
    n -= 1
```
- A) `3 2 1 `  
- B) `3 2 1 0 `  
- C) `1 2 3 `  
- D) Infinite loop  

**Q6.** Which statement skips the rest of the current loop iteration and jumps to the next iteration?  
- A) `stop`  
- B) `break`  
- C) `continue`  
- D) `pass`  

---

## Section C: Logical Thinking (3 Marks)

**Q7.** All developers in a team use Git. Priya is a developer in the team. What must be true?  
- A) Everyone who uses Git is in Priya's team  
- B) Priya uses Git  
- C) Priya only writes Python  
- D) No one else uses Git  

**Q8.** A program must check if a year is even AND divisible by 5. Which condition works?  
- A) `year % 2 == 0 or year % 5 == 0`  
- B) `year % 2 == 0 and year % 5 == 0`  
- C) `year // 2 == 0 and year // 5 == 0`  
- D) `year != 2 and year != 5`  

**Q9.** Which sequence follows the rule "multiply by 2, then add 1" starting from `1`?  
- A) `1, 2, 4, 8, 16`  
- B) `1, 3, 7, 15, 31`  
- C) `1, 3, 5, 7, 9`  
- D) `1, 2, 5, 10, 17`  

---

## Section D: Problem-Solving Fundamentals (3 Marks)

**Q10.** Before writing code for a new software problem, what is the BEST first step?  
- A) Copy code from the internet immediately  
- B) Understand inputs, expected outputs, constraints, and break into smaller steps  
- C) Add animations and styling first  
- D) Skip testing until the end  

**Q11.** You want to swap the values of two variables `a` and `b` using a temporary variable `temp`. Which order is correct?  
- A) `a = b; b = a; temp = a`  
- B) `temp = a; a = b; b = temp`  
- C) `temp = a; b = temp; a = b`  
- D) `a = temp; temp = b; b = a`  

**Q12.** Which test case is an **edge case** when writing a function `is_positive(n)`?  
- A) `n = 10`  
- B) `n = 0`  
- C) `n = 25`  
- D) `n = 100`  

---

## Section E: Debugging Fundamentals (3 Marks)

**Q13.** Which error occurs when you write `if x = 5:` instead of `if x == 5:` in Python?  
- A) `ZeroDivisionError`  
- B) `SyntaxError`  
- C) `KeyError`  
- D) `FileNotFoundError`  

**Q14.** A loop meant to run 5 times runs forever because `count += 1` was forgotten inside a `while count < 5:` block. What kind of bug is this?  
- A) Logic bug causing an infinite loop  
- B) Missing import error  
- C) Hardware failure  
- D) Network timeout  

**Q15.** What is the most helpful first action when a program crashes with a traceback error?  
- A) Delete the entire file and restart  
- B) Read the last line (error type/message) and the file/line number shown in the traceback  
- C) Ignore the message and keep re-running it  
- D) Rename the file  

---

## Short Answer Sheet (Optional — Fill if answering manually)

```text
Q1: ___   Q2: ___   Q3: ___
Q4: ___   Q5: ___   Q6: ___
Q7: ___   Q8: ___   Q9: ___
Q10: ___  Q11: ___  Q12: ___
Q13: ___  Q14: ___  Q15: ___
```
