# main.py
import time
from puzzle_generator import generate_puzzle
from tracker import PerformanceTracker
from adaptive_engine import RuleBasedAdaptiveEngine

def choose_initial_level():
    while True:
        print("Choose starting difficulty: 1) Easy  2) Medium  3) Hard")
        choice = input("Enter 1 / 2 / 3: ").strip()
        if choice == "1":
            return "Easy"
        if choice == "2":
            return "Medium"
        if choice == "3":
            return "Hard"
        print("Invalid choice, please try again.")

def main():
    print("Math Adventures — Adaptive Learning Prototype")
    name = input("Enter learner's name: ").strip() or "Learner"
    current = choose_initial_level()
    tracker = PerformanceTracker()
    engine = RuleBasedAdaptiveEngine(tracker)

    print(f"\nHello {name}! We'll start at {current}. Type 'quit' anytime to exit.\n")
    rounds = 15
    for i in range(1, rounds + 1):
        question, answer = generate_puzzle(current)
        print(f"Problem {i} [{current}]: {question}")
        start = time.time()
        user_input = input("Answer: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Ending session early.")
            break
        try:
            user_ans = float(user_input)
        except ValueError:
            print("Invalid input — counted as incorrect.")
            user_ans = None
        end = time.time()
        time_taken = end - start
        correct = (user_ans == answer)
        if correct:
            print(f"Correct! (time: {time_taken:.2f}s)\n")
        else:
            print(f"Incorrect. Correct answer: {answer}. (time: {time_taken:.2f}s)\n")

        tracker.record(question, correct, time_taken, current)
        next_level = engine.next_difficulty(current)
        if next_level != current:
            print(f"Difficulty will change: {current} -> {next_level}\n")
        current = next_level

    total = tracker.total_questions()
    accuracy = tracker.accuracy() * 100
    avg_time = tracker.average_time()
    transitions = tracker.difficulty_transitions()

    print("\n=== Session Summary ===")
    print(f"Learner: {name}")
    print(f"Problems attempted: {total}")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"Average response time: {avg_time:.2f}s")
    print(f"Difficulty progression: {transitions}")
    if accuracy >= 0.8:
        rec = "Increase starting difficulty next time (or keep challenging)."
    elif accuracy >= 0.5:
        rec = "Keep same level; practice more."
    else:
        rec = "Decrease starting difficulty and focus on basics."
    print(f"Recommendation: {rec}")
    print("=========================\n")
    print("Thanks for trying Math Adventures!")

if __name__ == "__main__":
    main()
