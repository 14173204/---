def calc_end_minute(start_minute: int, duration: int) -> int:
    return (start_minute + duration) % (24 * 60)


if __name__ == "__main__":
    print(calc_end_minute(540, 25))