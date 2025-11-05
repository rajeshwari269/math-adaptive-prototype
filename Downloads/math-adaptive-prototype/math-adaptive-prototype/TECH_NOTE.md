# Technical Note — Math Adventures Adaptive Prototype

## Objective
Build a minimal adaptive math learning prototype for children (5–10) that:
- generates math puzzles,
- tracks performance (correctness and response time),
- adapts difficulty dynamically,
- displays an end-of-session summary.

## Architecture & Flow
1. **Main (CLI)** — Orchestrates the session: takes learner name and initial difficulty, loops problems, records responses, and shows summary.
2. **Puzzle Generator** (`puzzle_generator.py`) — For each difficulty:
   - Easy: simple addition/subtraction (1–10).
   - Medium: larger add/subtract or small multiplications.
   - Hard: larger multiplications and integer divisions.
3. **Tracker** (`tracker.py`) — Logs each attempt: question text, correctness (bool), time taken (seconds), and difficulty used.
4. **Adaptive Engine** (`adaptive_engine.py`) — Rule-based engine that inspects recent performance (sliding window of last 3 attempts) and decides whether to increase, decrease, or keep difficulty.

## Adaptive Logic
- Window: last 3 attempts.
- Time thresholds (seconds): Easy=8, Medium=12, Hard=20.
- Rules:
  - If at least 2/3 correct and avg response time <= threshold → increase difficulty (up to Hard).
  - If at most 1/3 correct (i.e., 0 or 1 correct out of 3) → decrease difficulty (down to Easy).
  - Otherwise, keep the same level.

## Key Metrics Tracked
- **Correctness (per question)** — used to compute accuracy and recent success rate.
- **Response time (per question)** — used to detect if learner is answering confidently and quickly.
- **Recent window performance** — determines local trend for adaptation.
- **Difficulty transitions** — recorded to analyze how the system adapted during the session.

## Why this approach
- **Explainable**: Rule-based decisions are easy to justify (important for educational contexts).
- **Low data requirement**: Works without training data — suitable for prototype and early trials.
- **Tunable**: Thresholds and window size can be adjusted based on observation/teacher feedback.

## Next steps
- Build a simple web UI (Streamlit) for better usability.
- Collect anonymized session logs to train ML models later.
- Calibrate thresholds with real learners.
