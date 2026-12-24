correct_pin = "1234"
attempts = 3
while attempts > 0:
    pin = input("Enter your 4-digit PIN: ")
    if pin == correct_pin:
        print("Access granted!")
        break
    attempts -= 1
    print(f"Incorrect PIN. Remaining attempts: {attempts}")
if attempts == 0:
    print("Card blocked!")

################################################################    

n = int(input("Enter a positive number: "))
total = 0
for number in range(2, n + 1, 2):
    total += number
print(f"The sum of even numbers from 1 to {n} is: {total}")
#################################################################
text = input("Enter a string: ")
result = ""
for char in text:
    if char.isdigit():
        continue
    result += char
print(result)