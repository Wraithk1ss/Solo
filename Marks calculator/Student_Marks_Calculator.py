 # --- Get user info ---
username = input("Enter your name: ")
age = int(input("What is your age? "))
num = int(input("How many subjects do you have? "))

# --- Get subject names ---
Subject1 = input("What is subject 1? ")
Subject2 = input("What is subject 2? ")
Subject3 = input("What is subject 3? ")

s1 = Subject1
s2 = Subject2
s3 = Subject3

# --- Get marks for each subject ---
Mark1 = float(input(f"What are your marks in {s1}? "))
Mark2 = float(input(f"What are your marks in {s2}? "))
Mark3 = float(input(f"What are your marks in {s3}? "))

# --- Get max marks for each subject ---
Max_marks1 = float(input(f"What are the max marks in {s1}? "))
Max_marks2 = float(input(f"What are the max marks in {s2}? "))
Max_marks3 = float(input(f"What are the max marks in {s3}? "))

# --- Calculate percentages ---
Percentage_1 = (Mark1 / Max_marks1) * 100
Percentage_2 = (Mark2 / Max_marks2) * 100
Percentage_3 = (Mark3 / Max_marks3) * 100

# --- Determine pass/fail ---
Passed = Percentage_1 >= 60
Failed = Percentage_1 < 60

# --- Display summary ---
print("\n--- Summary ---")
print(f"Name: {username}, Age: {age}")
print(f"{s1}: {Mark1}/{Max_marks1} → {Percentage_1:.2f}%")
print(f"{s2}: {Mark2}/{Max_marks2} → {Percentage_2:.2f}%")
print(f"{s3}: {Mark3}/{Max_marks3} → {Percentage_3:.2f}%")

print(f"\nTotal: {Mark1 + Mark2 + Mark3}/{Max_marks1 + Max_marks2 + Max_marks3}")
overall_percentage = ((Mark1 + Mark2 + Mark3) / (Max_marks1 + Max_marks2 + Max_marks3)) * 100
print(f"Overall Percentage: {overall_percentage:.2f}%")
print(f"Passed: {Passed}")
