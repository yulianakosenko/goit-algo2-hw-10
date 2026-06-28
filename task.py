from dataclasses import dataclass, field


@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set
    assigned_subjects: set = field(default_factory=set)


def create_schedule(subjects, teachers):
    """
    Створює розклад за допомогою
    жадібного алгоритму покриття множини.
    """

    uncovered_subjects = subjects.copy()

    schedule = []

    while uncovered_subjects:

        best_teacher = None
        best_subjects = set()

        for teacher in teachers:

            available = (
                teacher.can_teach_subjects
                & uncovered_subjects
            )

            if (
                len(available) > len(best_subjects)
                or (
                    len(available) == len(best_subjects)
                    and len(available) > 0
                    and (
                        best_teacher is None
                        or teacher.age < best_teacher.age
                    )
                )
            ):

                best_teacher = teacher
                best_subjects = available

        if best_teacher is None or len(best_subjects) == 0:
            return None

        best_teacher.assigned_subjects = best_subjects

        uncovered_subjects -= best_subjects

        schedule.append(best_teacher)

    return schedule


if __name__ == "__main__":

    subjects = {
        "Математика",
        "Фізика",
        "Хімія",
        "Інформатика",
        "Біологія",
    }

    teachers = [

        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),

        Teacher(
            "Марія",
            "Петренко",
            38,
            "m.petrenko@example.com",
            {"Хімія"},
        ),

        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),

        Teacher(
            "Наталія",
            "Шевченко",
            29,
            "n.shevchenko@example.com",
            {"Біологія", "Хімія"},
        ),

        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),

        Teacher(
            "Олена",
            "Гриценко",
            42,
            "o.grytsenko@example.com",
            {"Біологія"},
        ),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:

        print("=" * 60)
        print("РОЗКЛАД ЗАНЯТЬ")
        print("=" * 60)

        for teacher in schedule:

            print(
                f"{teacher.first_name} "
                f"{teacher.last_name}"
            )

            print(
                f"Вік: {teacher.age}"
            )

            print(
                f"Email: {teacher.email}"
            )

            print(
                "Предмети: "
                + ", ".join(
                    sorted(
                        teacher.assigned_subjects
                    )
                )
            )

            print("-" * 60)

    else:

        print(
            "Неможливо покрити "
            "всі предмети "
            "наявними викладачами."
        )