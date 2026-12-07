"""
Study Log: the Python Intro final project (one possible solution).

Run from inside this folder:  cd 12-final-project  then  python solution.py
Sessions are saved to study_log.csv, one "subject,minutes" line each.
"""
LOG_FILE = "study_log.csv"


def format_minutes(minutes):
    """Turn a number of minutes into "Xh YYm", e.g. 125 -> "2h 05m"."""
    return f"{minutes // 60}h {minutes % 60:02d}m"


def load_sessions(path):
    """Return a list of (subject, minutes) tuples from the log file.
    If the file doesn't exist yet, return an empty list."""
    sessions = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue                     # skip blank lines
                subject, minutes = line.rsplit(",", 1)
                sessions.append((subject, int(minutes)))
    except FileNotFoundError:
        pass                                     # first run: no log yet
    return sessions


def save_session(path, subject, minutes):
    """Add one session to the end of the log file."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{subject},{minutes}\n")


def get_int(prompt, low, high):
    """Ask until the user types a whole number from low to high (Lesson 10)."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  That's not a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Enter a number from {low} to {high}.")


def totals_by_subject(sessions):
    """Return a dictionary of subject -> total minutes (Lesson 9's counting pattern)."""
    totals = {}
    for subject, minutes in sessions:
        totals[subject] = totals.get(subject, 0) + minutes
    return totals


def show_summary(sessions):
    if not sessions:
        print("\nNo sessions yet. Add one first.")
        return
    total = 0
    longest = sessions[0]
    for session in sessions:                     # accumulator pattern (Lesson 6)
        total += session[1]
        if session[1] > longest[1]:
            longest = session
    print(f"\n{len(sessions)} sessions, {format_minutes(total)} total")
    totals = totals_by_subject(sessions)
    for subject in sorted(totals, key=totals.get, reverse=True):
        print(f"  {subject:<12}{format_minutes(totals[subject])}")
    print(f"Longest session: {longest[0]}, {format_minutes(longest[1])}")


def add_session(sessions):
    subject = input("Subject: ").strip().title()
    if not subject or "," in subject:
        print("  Subject can't be empty or contain a comma.")
        return
    minutes = get_int("Minutes (1-600): ", 1, 600)
    sessions.append((subject, minutes))
    save_session(LOG_FILE, subject, minutes)
    print(f"  Saved: {subject}, {format_minutes(minutes)}")


def main():
    sessions = load_sessions(LOG_FILE)
    print(f"Study Log: {len(sessions)} sessions loaded")
    while True:
        print("\n1) Add a session   2) Show summary   3) Quit")
        choice = input("> ").strip()
        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            show_summary(sessions)
        elif choice == "3":
            print("See you next session.")
            break
        else:
            print("  Type 1, 2 or 3.")


if __name__ == "__main__":
    main()
