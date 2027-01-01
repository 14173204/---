def calc_end_minute(start_minute: int, duration: int) -> int:
    return (start_minute + duration) % (24 * 60)


def total_focus_minutes(sessions: list[int]) -> int:
    return sum(sessions)


def suggest_break(focus_minutes: int) -> int:
    if focus_minutes <= 0:
        return 0
    return 15 if focus_minutes >= 50 else 5


if __name__ == "__main__":
    sessions = [25, 25, 50]
    total = total_focus_minutes(sessions)
    print("End minute:", calc_end_minute(540, sessions[0]))
    print("Total focus:", total)
    print("Suggested break:", suggest_break(total))