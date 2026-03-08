# Terry Norman
# March 5, 2026
# P2HW2
# This program enters the users grade for six modules, compiles them on a list, and displays the lowest abd highest grades, and the sum and average of their grades
print()
# Pseudocode
# 1. Ask the user to enter their grade for six modules
# 2. Store the grades in a list
# 3. Use the min() function to find the lowest grade
# 4. Use the max() function to find the highest grade
# 5. Use the sum() function to find the total of the grades
# 6. Calculate the average by dividing the total by the number of grades
# 7. Display the results to the user with proper formatting
print()
#Get grades from the user
module1 = float(input("Enter your grade for module 1: "))
module2 = float(input("Enter your grade for module 2: "))
module3 = float(input("Enter your grade for module 3: "))
module4 = float(input("Enter your grade for module 4: "))
module5 = float(input("Enter your grade for module 5: "))
module6 = float(input("Enter your grade for module 6: "))
print()
# Store the grades in a list
lowest_grade = min(module1, module2, module3, module4, module5, module6)
highest_grade = max(module1, module2, module3, module4, module5, module6)
total = module1 + module2 + module3 + module4 + module5 + module6
average = total / 6
print()
# Display the results
print(f"Your lowest grade is: {lowest_grade}")
print(f"Your highest grade is: {highest_grade}")
print(f"The total of your grades is: {total}")
print(f"The average of your grades is: {average}")
print ("----- End of Program -----")