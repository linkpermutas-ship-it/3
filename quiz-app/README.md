# Quiz App

A trivia quiz built from the "Quiz App" idea in [florinpop17/app-ideas](https://github.com/florinpop17/app-ideas) (Tier 1 - Beginner).

## Features

- Start screen with a "Start Quiz" button
- 10 multiple-choice questions pulled live from the [Open Trivia Database](https://opentdb.com/) API
- Sequential question flow with instant correct/incorrect feedback
- Running timer while the quiz is in progress
- Results screen showing time elapsed, correct answer count, and pass/fail status (pass at 60%+)
- Restart button to try again with a fresh set of questions

## Usage

Open `index.html` in a browser (requires internet access to fetch questions), or serve the folder locally:

```bash
cd quiz-app
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.
