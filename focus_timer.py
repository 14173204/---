def calc_end_minute(start_minute: int, duration: int) -> int:
    return (start_minute + duration) % (24 * 60)


def total_focus_minutes(sessions: list[int]) -> int:
    return sum(sessions)


if __name__ == "__main__":
    sessions = [25, 25, 50]
    print("End minute:", calc_end_minute(540, sessions[0]))
    print("Total focus:", total_focus_minutes(sessions))