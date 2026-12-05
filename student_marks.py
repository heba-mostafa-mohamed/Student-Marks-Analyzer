import csv


def get_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def main():
    mark_columns = ("quiz", "midterm", "assignment", "final")

    with open("marks.csv", newline="", encoding="utf-8") as csv_file:
        students = list(csv.DictReader(csv_file))
        if not students:
            print("No student records found in marks.csv.")
            return

        for student in students:
            student_id = student["student_id"]
            name = student["name"]
            marks = []

            for column in mark_columns:
                value = student.get(column)
                if value is None or not value.strip():
                    print(
                        f"Warning: Skipping {student_id} ({name}): "
                        f"missing {column} mark."
                    )
                    break

                try:
                    mark = float(value)
                except ValueError:
                    print(
                        f"Warning: Skipping {student_id} ({name}): "
                        f"{column} mark {value!r} is not numeric."
                    )
                    break

                if not 0 <= mark <= 100:
                    print(
                        f"Warning: Skipping {student_id} ({name}): "
                        f"{column} mark {mark:g} is outside 0-100."
                    )
                    break

                marks.append(mark)
            else:
                average = sum(marks) / 4
                print(
                    f"{student_id} - {name}: "
                    f"{average:.2f} - {get_grade(average)}"
                )


if __name__ == "__main__":
    main()
