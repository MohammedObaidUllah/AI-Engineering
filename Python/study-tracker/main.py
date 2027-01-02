import json
from pathlib import Path

FILE_PATH = Path(__file__).with_name("study_sessions.json")

def load_sessions():
    if FILE_PATH.exists():
        try:
            with open(FILE_PATH, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            raise SystemExit("Error: The study sessions file contains invalid JSON.")

    return []

def save_sessions(sessions):
    with open(FILE_PATH, "w") as file:
        json.dump(sessions, file, indent=4)

def get_valid_minutes():
    while True:
        try:
            minutes = int(input("Enter minutes: "))
            if minutes <= 0:
                print("Error: Minutes should be greater than zero.")
                continue
            return minutes
        except ValueError:
            print("Error: Enter valid minutes value.")


def add_sessions(sessions):
    while True:
        topic = input("Enter topic: ").strip()

        if topic:
            break
        print("Error: Topic cannot be empty")

    minutes = get_valid_minutes()
    sessions.append({
        "topic": topic,
        "minutes": minutes
    })
    
    print("Session added successfully!")


def display_sessions(sessions):
    if not sessions:
        print("No sessions to display")
        return

    for session in sessions:
        print(f"{session['topic']} - {session['minutes']} minutes")

def total_minutes(sessions):
    return sum(session["minutes"] for session in sessions)

def main():
    sessions = load_sessions()
    while True:

        print("--- Study Session Tracker ---")
        print()

        print("1. Add session")
        print("2. Display sessions")
        print("3. Total study time")
        print("4. Exit")

        choice = input("Enter choice:")

        if choice == "1":
            add_sessions(sessions)
            save_sessions(sessions)
        elif choice == "2":
            display_sessions(sessions)
        elif choice == "3":
            total = total_minutes(sessions)
            print(f"Total study time: {total} minutes")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Error: Enter valid choice")
            continue

if __name__ == "__main__":
    main()
