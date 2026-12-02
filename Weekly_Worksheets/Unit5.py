# Unit 5 Consolidate - Task 1
# A small utility demonstrating comments and Python standard-library packages.

from datetime import datetime
from statistics import mean


def record_readings():
    """Collect numerical readings entered by the user."""
    readings = []

    print("Simple Reading Summary")
    print("Enter numbers one by one. Type 'done' to finish.")

    while True:
        entry = input("Enter a reading: ").strip()

        if entry.lower() == "done":
            break

        try:
            readings.append(float(entry))
        except ValueError:
            print("Please enter a number or type 'done'.")

    return readings


def show_summary(readings):
    """Use statistics and datetime libraries to summarise the readings."""
    if not readings:
        print("No readings were entered.")
        return

    # The mean function from the statistics package calculates the average.
    average = mean(readings)

    # datetime provides the current date and time for the report.
    report_time = datetime.now().strftime("%Y-%m-%d %H:%M")

    print("\n----- READING REPORT -----")
    print("Report created:", report_time)
    print("Number of readings:", len(readings))
    print("Lowest reading:", min(readings))
    print("Highest reading:", max(readings))
    print("Average reading:", round(average, 2))


def main():
    """Control the utility program."""
    values = record_readings()
    show_summary(values)


if __name__ == "__main__":
    main()
