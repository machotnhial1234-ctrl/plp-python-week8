
# PERSONAL MINI-TOOLKIT
# Week 8 Final Python Project

# Tool 1: A calculator that performs basic mathematical operations.
def calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("Choose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        operation = input("Enter your choice (1-4): ")

        if operation == "1":
            result = num1 + num2
            print(f"The answer is: {result}")

        elif operation == "2":
            result = num1 - num2
            print(f"The answer is: {result}")

        elif operation == "3":
            result = num1 * num2
            print(f"The answer is: {result}")

        elif operation == "4":
            if num2 == 0:
                print("Sorry, you cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"The answer is: {result}")

        else:
            print("Invalid operation. Please choose 1-4.")

    except ValueError:
        print("Please enter valid numbers.")


# Tool 2: A to-do list that allows users to manage their tasks.
def todo_list():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

                try:
                    number = int(input("Enter the task number to remove: "))

                    if 1 <= number <= len(tasks):
                        removed = tasks.pop(number - 1)
                        print(f"Task '{removed}' removed successfully!")
                    else:
                        print("That task number does not exist.")

                except ValueError:
                    print("Please enter a valid task number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select 1-4.")


# Tool 3: Checks whether a number is even, odd, positive or negative.
def number_checker():
    print("\n--- NUMBER CHECKER ---")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")

        if number > 0:
            print(f"{number} is positive.")
        elif number < 0:
            print(f"{number} is negative.")
        else:
            print("The number is zero.")

    except ValueError:
        print("Please enter a valid whole number.")


# Main program: Displays the menu until the user chooses to quit.
def main():
    print("================================")
    print("WELCOME TO MY PERSONAL MINI-TOOLKIT!")
    print("================================")

    while True:
        print("\nPlease choose a tool:")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Number Checker")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            number_checker()

        elif choice == "4":
            print("\nThank you for using my toolkit!")
            print("Goodbye!")

            break

        else:
            print("Invalid choice. Please select a number from 1 to 4.")


# Start the program.
if __name__ == "__main__":
    main()
