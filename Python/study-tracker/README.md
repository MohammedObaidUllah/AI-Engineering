# Study Session Tracker

A Python command-line application for recording study sessions and calculating total study time.

## Features

- Add study sessions with a topic and duration in minutes.
- Display all recorded sessions.
- Calculate total study time.
- Validate nonempty topics, positive integer durations, and menu choices.
- Exit through an interactive menu.

## Requirements

- Python 3
- No third-party dependencies

## Usage

From the AI-Engineering repository root:

```bash
cd Python/study-tracker
python main.py
```

## Example

```text
--- Study Session Tracker ---

1. Add session
2. Display sessions
3. Total study time
4. Exit
Enter choice:1
Enter topic: Python
Enter minutes: 45
Session added successfully!
```

Selecting option 2 displays `Python - 45 minutes`.
Selecting option 3 displays `Total study time: 45 minutes`.

## Python Concepts

- Lists and dictionaries
- Functions and separation of concerns
- Loops and conditional statements
- Exception handling with `try` and `except`
- Generator expressions and `sum()`
- Input validation and the main entry-point guard

## Complexity

Let n be the number of recorded sessions, excluding input and output character costs.

| Operation | Time | Auxiliary space |
|---|---|---|
| Add a valid session | Amortized O(1) | O(1) |
| Display sessions | O(n) | O(1) |
| Calculate total study time | O(n) | O(1) |

Session storage uses O(n) records.

## Limitations

Sessions are stored in memory and are lost when the program exits. The current version does not support editing or deleting sessions, persistent storage, or date-based reports.
