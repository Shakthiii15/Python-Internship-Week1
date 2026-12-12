# Student Marks and Grade Calculator

print("===== STUDENT MARKS CALCULATOR =====")

# Get student details
name = input("Enter student name: ")

# Get marks for five subjects
sub1 = float(input("Enter Tamil marks: "))
sub2 = float(input("Enter English marks: "))
sub3 = float(input("Enter Maths marks: "))
sub4 = float(input("Enter Science marks: "))
sub5 = float(input("Enter Computer Science marks: "))

# Calculate total and percentage
total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = (total / 500) * 100

# Display results
print("\n===== STUDENT RESULT =====")

print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

# Calculate grade
if percentage >= 90:
    print("Grade: A")

elif percentage >= 80:
    print("Grade: B")

elif percentage >= 70:
    print("Grade: C")

elif percentage >= 50:
    print("Grade: D")

else:
    print("Grade: Fail")
