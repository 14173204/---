def format_minute_to_hhmm(minute: int) -> str:
    if not (0 <= minute < 24 * 60):
        raise ValueError("minute must be between 0 and 1439")
    return f"{minute // 60:02d}:{minute % 60:02d}"


def calc_end_minute(start_minute: int, duration: int) -> int:
    if duration < 0:
        raise ValueError("duration must be non-negative")
    return (start_minute + duration) % (24 * 60)


def total_focus_minutes(sessions: list[int]) -> int:
    if any(m < 0 for m in sessions):
        raise ValueError("session minutes must be non-negative")
    return sum(sessions)


def suggest_break(focus_minutes: int) -> int:
    if focus_minutes <= 0:
        return 0
    return 15 if focus_minutes >= 50 else 5


if __name__ == "__main__":
    sessions = [25, 25, 50]
    end_min = calc_end_minute(540, sessions[0])
    total = total_focus_minutes(sessions)
    print("End time:", format_minute_to_hhmm(end_min))
    print("Total focus:", total)
    print("Suggested break:", suggest_break(total))