# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (nested tuples)

def letter_grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


n = int(input("Number of students: "))
students = []
for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    roll_no = int(input("Roll no: "))
    name = input("Name: ").strip()
    marks = tuple(float(input(f"Marks in subject {k} (out of 100): ")) for k in range(1, 5))
    students.append((roll_no, name, marks))
students = tuple(students)              # tuple of tuples

results = []
print("\n{:<6}{:<14}{:>8}{:>8}{:>7}".format("Roll", "Name", "Total", "Perc%", "Grade"))
print("-" * 43)
for roll_no, name, (m1, m2, m3, m4) in students:       # tuple unpacking
    total = m1 + m2 + m3 + m4
    perc = total / 4
    grade = letter_grade(perc)
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll_no, name, total, perc, grade, passed_all))
    print("{:<6}{:<14}{:>8.1f}{:>8.2f}{:>7}".format(roll_no, name, total, perc, grade))

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass Topper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest Scorer: {lowest[1]} ({lowest[3]:.2f}%)")

subject_marks = list(zip(*[s[2] for s in students]))
print("\nSubject-wise averages:")
for idx, col in enumerate(subject_marks, 1):
    print(f"  Subject {idx}: {sum(col) / len(col):.2f}")

print("\nStudents passing all subjects:", sum(1 for r in results if r[5]))

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRanked (by percentage):")
for rank, name in enumerate(ranked, 1):
    print(f"  {rank}. {name}")
print("Ranked tuple:", ranked)
