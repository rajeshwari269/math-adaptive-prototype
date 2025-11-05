# puzzle_generator.py
import random
from typing import Tuple

def generate_puzzle(level: str) -> Tuple[str, float]:
    """
    Returns (question_text, numeric_answer)
    level: "Easy", "Medium", "Hard"
    """
    if level == "Easy":
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        op = random.choice(['+', '-'])
        if op == '+':
            return f"{a} + {b} = ?", a + b
        else:
            a, b = max(a, b), min(a, b)
            return f"{a} - {b} = ?", a - b

    elif level == "Medium":
        op = random.choice(['+', '-', '*'])
        if op == '+':
            a = random.randint(5, 50)
            b = random.randint(5, 50)
            return f"{a} + {b} = ?", a + b
        elif op == '-':
            a = random.randint(10, 60)
            b = random.randint(1, 40)
            a, b = max(a, b), min(a, b)
            return f"{a} - {b} = ?", a - b
        else:
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            return f"{a} × {b} = ?", a * b

    elif level == "Hard":
        op = random.choice(['*', '/'])
        if op == '*':
            a = random.randint(6, 20)
            b = random.randint(6, 20)
            return f"{a} × {b} = ?", a * b
        else:
            divisor = random.randint(2, 12)
            quotient = random.randint(2, 12)
            dividend = divisor * quotient
            return f"{dividend} ÷ {divisor} = ?", quotient

    else:
        return generate_puzzle("Easy")
