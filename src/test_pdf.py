from modules.progress import (
    create_database,
    save_score,
    get_progress
)

create_database()

save_score(
    student_name="Student",
    topic="Data Structures",
    score=8,
    total_questions=10
)

records = get_progress()

print("AI StudyMate Learning Progress")
print("==============================")

for record in records:
    print("Student:", record[1])
    print("Topic:", record[2])
    print("Score:", record[3])
    print("Total Questions:", record[4])

print("\nSQLITE TEST SUCCESSFUL!")