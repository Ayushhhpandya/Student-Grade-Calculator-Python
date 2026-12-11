# Student Grade Calculator

# Input marks for each subject
subject1 = int(input("Enter marks obtained in Subject 1 (out of 100): "))
subject2 = int(input("Enter marks obtained in Subject 2 (out of 100): "))
subject3 = int(input("Enter marks obtained in Subject 3 (out of 100): "))

# Calculate total marks
total_marks = subject1 + subject2 + subject3

# Calculate average percentage
average_percentage = total_marks / 3

# Determine grade based on average percentage
if average_percentage >= 90:
    grade = 'A'
elif average_percentage >= 80:
    grade = 'B'
elif average_percentage >= 70:
    grade = 'C'
elif average_percentage >= 60:
    grade = 'D'
else:
    grade = 'F'

# Display results
print("\nResults:")
print("Total Marks:", total_marks)
print("Average Percentage:", average_percentage, "%")
print("Grade:", grade)
