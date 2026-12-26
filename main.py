"""Write the meeting doze-off excuse to entry.txt."""
import os

LINE = "Sorry, I wasn't asleep, I was buffering at 99%; this meeting has been loading since Tuesday."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
