# se-lab1-carvajal

## About me

- **Name:** Christian Ezekiel L. Carvajal
- **Section:** BSCS 3213L 9413-AY226
- **Goal for this course:** Build reliable software projects with clean Git workflows, automated tests, and consistent documentation habits.

## Project idea

I want to build a student course and exam reviewer portal (like CEC-Reviewer) that helps BSCS students organize lecture notes, study guides, and practice quizzes in one place.

## Setup

```text
$ git --version
git version 2.56.1.windows.1

$ python --version
Python 3.15.2

$ code --version
1.148.0
661626d0e72f97806550790a98fb87116c9db825
x64
```

## Reflection

1. **What did the AI get right, and what did it get wrong or leave out?**
   The AI got the basic math right with `sum(grades) / len(grades)` for normal lists and single grades. It left out empty-list handling. Running `pytest` caught a `ZeroDivisionError` on `[]`, so I added an `if not grades: return 0` guard to fix it.

2. **Why should you write tests before trusting AI-generated code?**
   AI code can look completely fine while hiding edge-case bugs. Writing tests first locks down what the function must do before I rely on it. Running those checks gives me proof that the code passes instead of just hoping it works.

3. **Why does it matter that your commits show your real name and email?**
   GitHub links commits to your account through the email configured in Git, so a mismatched email leaves your contributions uncredited. Using your real name makes your commit history clear to instructors and teammates who review who wrote each change. It also builds a real, verifiable record of your own coding work.

