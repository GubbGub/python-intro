"""
Study Log: the Python Intro final project (starter).

Run from inside this folder:  cd 12-final-project  then  python exercise.py
Work through the milestones in README.md. Replace each `pass` with real code.
"""
LOG_FILE = "study_log.csv"


def format_minutes(minutes):
    """Turn a number of minutes into "Xh YYm", e.g. 125 -> "2h 05m".  (Milestone 1)"""
    pass


def load_sessions(path):
    """Return a list of (subject, minutes) tuples read from the log file.
    If the file doesn't exist yet, return an empty list.  (Milestone 6)"""
    return []   # placeholder so the program runs before Milestone 6


def save_session(path, subject, minutes):
    """Add one "subject,minutes" line to the end of the log file.  (Milestone 6)"""
    pass


def get_int(prompt, low, high):
    """Ask until the user types a whole number from low to high, then return it.  (Milestone 3)"""
    pass


def totals_by_subject(sessions):
    """Return a dictionary of subject -> total minutes.  (Milestone 5)"""
    pass


def show_summary(sessions):
    """Print the number of sessions, the total time, the time per subject
    (largest first) and the longest session.  (Milestone 5)"""
    pass


def add_session(sessions):
    """Ask for a subject and minutes, add (subject, minutes) to the list,
    save it, and confirm.  (Milestone 4)"""
    pass


def main():
    """Load the log, then show the menu until the user quits.  (Milestone 2)"""
    sessions = load_sessions(LOG_FILE)
    print(f"Study Log: {len(sessions)} sessions loaded")
    # your menu loop goes here


if __name__ == "__main__":
    main()
