# Eligibility for Pancard
age = int(input("Enter your age:"))
if age >= 18:
    print("Eligible to Pan Card.")
else:
    print("Not eligible to Pan Card.")


# temperature
temperature = int(input("Enter the temperature"))
if temperature >25:
    print("Hot")
else:
    print("Normal")

# Eligibility for Exam
attendance = float(input("Enter your Attendance"))
if attendance >= 90:
    print("eligible for exam")
elif attendance >= 80:
    print("pay penalty 500 rupees")
elif attendance >= 70:
    print("pay penalty 1000 rupees")
else:
    print("Not Eligible for Exam")

