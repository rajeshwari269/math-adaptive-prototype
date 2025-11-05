# adaptive_engine.py
from typing import Literal
from tracker import PerformanceTracker

Difficulty = Literal["Easy", "Medium", "Hard"]

class RuleBasedAdaptiveEngine:
    def __init__(self, tracker: PerformanceTracker):
        self.tracker = tracker
        self.order = ["Easy", "Medium", "Hard"]

    def next_difficulty(self, current: Difficulty) -> Difficulty:
        num_correct, avg_time = self.tracker.recent_performance(window=3)
        time_thresholds = {"Easy": 8.0, "Medium": 12.0, "Hard": 20.0}
        idx = self.order.index(current)

        if num_correct >= 2 and avg_time <= time_thresholds[current]:
            if idx < len(self.order) - 1:
                return self.order[idx + 1]
            else:
                return current

        if num_correct <= 1:
            if idx > 0:
                return self.order[idx - 1]
            else:
                return current

        return current
