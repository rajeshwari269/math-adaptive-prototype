# tracker.py
import time
from typing import List, Dict

class PerformanceTracker:
    def __init__(self):
        # each entry: {question, correct (bool), time_taken (float), difficulty}
        self.entries: List[Dict] = []

    def record(self, question: str, correct: bool, time_taken: float, difficulty: str):
        self.entries.append({
            "question": question,
            "correct": correct,
            "time_taken": time_taken,
            "difficulty": difficulty
        })

    def total_questions(self) -> int:
        return len(self.entries)

    def accuracy(self) -> float:
        if not self.entries:
            return 0.0
        correct = sum(1 for e in self.entries if e['correct'])
        return correct / len(self.entries)

    def average_time(self) -> float:
        if not self.entries:
            return 0.0
        return sum(e['time_taken'] for e in self.entries) / len(self.entries)

    def recent_performance(self, window: int = 3):
        if not self.entries:
            return (0, 0.0)
        recent = self.entries[-window:]
        num_correct = sum(1 for e in recent if e['correct'])
        avg_time = sum(e['time_taken'] for e in recent) / len(recent)
        return (num_correct, avg_time)

    def difficulty_transitions(self):
        return [e['difficulty'] for e in self.entries]
