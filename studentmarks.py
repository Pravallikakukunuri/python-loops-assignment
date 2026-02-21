
students = ['Raj', 'Priya', 'Amit', 'Sneha', 'Karan']
 
subjects =('Math', 'Science', 'English')
marks={
    'Raj': {'Math': 85, 'Science': 78, 'English': 90},
    'Priya': {'Math': 92, 'Science': 88, 'English': 85},
    'Amit': {'Math': 70, 'Science': 75, 'English': 68},
    'Sneha': {'Math': 95, 'Science': 90, 'English': 92},
    'Karan': {'Math': 80, 'Science': 82, 'English': 78}

    
}
print("all students:", students)
students =students[0:3]             

print("first 3 students:", students)

average={ }
for student in students:
    total= sum(marks[student].values())
    avg = total / len(subjects)
    average[student] = avg
print("Average Marks for each student:")
for student, avg in average.items():
    print(f"{student}: {avg:.2f}") 
grades={ }
for student, avg in average.items():

    if avg >= 85:
        grades[student] = 'A'
    elif avg >= 70:
        grades[student] = 'B'
    else:
        grades[student] = 'C'
print("\nGrades for each student:")
for student in students:
    print(f"{student}: {grades[student]}")
top_student = max(average, key=average.get)
print("\nTop Student: ", top_student)
unique_grades = set(grades.values())
print("\nUnique Grades: ", unique_grades)             
    
    



