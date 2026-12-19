# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 1
# Question: 1.3

"""Immutable Student Gradebook Analytics (nested tuples)"""

SUBJECTS = ("Subject-1", "Subject-2", "Subject-3", "Subject-4")
PASS_MARK = 40  # per subject, out of 100


def grade_for(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def read_students():
    n = int(input("Number of students: "))
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = int(input("  Roll no : "))
        name = input("  Name    : ").strip()
        marks = tuple(float(input(f"  Marks in {s} (0-100): ")) for s in SUBJECTS)
        students += ((roll, name, marks),)     # tuple of tuples
    return students


def main():
    students = read_students()
    results = ()
    for roll, name, (m1, m2, m3, m4) in students:      # unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        passed_all = all(m >= PASS_MARK for m in (m1, m2, m3, m4))
        results += ((roll, name, total, pct, grade_for(pct), passed_all),)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>8}{'Percent':>10}{'Grade':>7}{'Pass':>7}")
    print("-" * 62)
    for roll, name, total, pct, grade, ok in results:
        print(f"{roll:<6}{name:<16}{total:>8.1f}{pct:>9.2f}%{grade:>7}{'Yes' if ok else 'No':>7}")
    print("=" * 62)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"Class topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for idx, subject in enumerate(SUBJECTS):
        avg = sum(s[2][idx] for s in students) / len(students)
        print(f"  {subject:<12}: {avg:.2f}")

    print(f"\nStudents passing all subjects: {sum(1 for r in results if r[5])}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
