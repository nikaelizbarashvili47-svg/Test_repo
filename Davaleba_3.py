try:
    age = int(input("შეიყვანეთ თქვენი ასაკი: "))
    if age < 0:
        print("გთხოვთ შეიყვანოთ სწორი ასაკი")
    else:
        if age < 5:
            price = 0
        elif age <= 12:
            price = 8
        elif age <= 64:
            price = 15
        else:
            price = 10
        print(f"თქვენი ბილეთის ფასი არის: {price} $")
except ValueError:
    print("გთხოვთ შეიყვანოთ მხოლოდ მთელი რიცხვები ასაკისთვის.")
##################################################################################
cart_total = 95.0  
is_vip = True            
is_guest = False           
promo_code = "SAVE10"      
if cart_total >= 50 or is_vip:
    print("თქვენ მიიღეთ უფასო მიწოდება.")
else:
    print("თქვენ გადაიხადეთ მიწოდების საფასური.")
if promo_code and not is_guest:
    final_total = cart_total * 0.9
    print("10% ფასდაკლება მიღებულია.")
else:
    final_total = cart_total
    print("ფასდაკლება არ მიღებულა.")
print(f"სრული თანხა: ${final_total:.2f}")
###################################################################################
correct_pin = 4422 
balance = 1250.0
requested_amount = 250.0
pin = int(input("Enter your PIN: "))
if pin == correct_pin:
    if requested_amount <= balance:
        balance = balance - requested_amount
        print(f"Withdrawal successful! Remaining balance: ${balance}")
    else:
        print("Amount of your balance isn't enough.")
else:
    print("Incorrect PIN. Access Denied.")