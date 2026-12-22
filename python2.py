name = input("Enter student name: ")

print("Enter marks in 5 subjects:")

m1 = float(input("Subject 1: "))
m2 = float(input("Subject 2: "))
m3 = float(input("Subject 3: "))
m4 = float(input("Subject 4: "))
m5 = float(input("Subject 5: "))

total = m1 + m2 + m3 + m4 + m5

average = total / 5

percentage = (total / 500) * 100

# Calculate grade
if m1 < 35 or m2 < 35 or m3 < 35 or m4 < 35 or m5 < 35:
    grade = "Fail"

elif percentage >= 90:
    grade = "A Grade"

elif percentage >= 75:
    grade = "B Grade"

elif percentage >= 60:
    grade = "C Grade"

else:
    grade = "Pass"

# Display results
print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Percentage:", percentage)
print("Grade:", grade)
