#1
first_name = input("First name: ").strip().capitalize()
last_name = input("Last name: ").strip().capitalize()

print(first_name, last_name)
#2
text = "My favorite thing is Python"

print(text.replace("thing", "language"))
print(text.find("Python"))
print(text[12:])
#3
name = input("Name: ").strip().capitalize()
company = input("Company: ").strip().capitalize()

print(f"Hello {name}, your workspace is {company}.")