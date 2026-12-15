#1

student_name = "Niko"    
student_age = 27         
average_score = 87.5     
is_enrolled = True       

print(student_name, type(student_name))
print(student_age, type(student_age))
print(average_score, type(average_score))
print(is_enrolled, type(is_enrolled))

#2 

birth_year = int(input("Enter your birth year: "))

approximate_age = 2026 - birth_year

print("You are approximately", approximate_age, "years old.")

#3

number = int(input("Enter a whole number: "))

print("Positive:", number > 0)
print("Negative:", number < 0)
print("Zero:", number == 0)
print("Even:", number % 2 == 0)
print("Odd:", number % 2 != 0)