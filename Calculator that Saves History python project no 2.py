history_file = "calculator_history.txt"

def show_history():
    try:
        file = open(history_file, "r")
        lines = file.readlines()
        
        if len(lines) == 0:
            print("No history found.")
        else:
            for line in reversed(lines):
                print(line.strip())
                
        file.close()
        
    except FileNotFoundError:
        print("No history found.")

def clear_histrory():
    file = open(history_file, "w")
    file.close()
    print("History cleared.")

def save_to_history(equation, result):
    file = open(history_file, "a")
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculator():
    parts = input("Enter an equation (e.g., 2 + 3): ").split()
    
    if len(parts) != 3:
        print("Invalid input. Please enter in the format: number operator number")
        return
        
    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])
    
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        print("Invalid operator. Please use +, -, *, or /.")
        return
    
    if int(result) == result:
        result = int(result)
        
    print("Your Result is :", result)
    
    equation = " ".join(parts)
    save_to_history(equation, result)

def main():
    print("Welcome to the Calculator that Saves History!")
    while True:
        user_input = input("Choose an option: (1) Calculate (2) Show History (3) Clear History (4) Exit: ")
        
        if user_input == "1":
            calculator()
        elif user_input == "2":
            show_history()
        elif user_input == "3":
            clear_histrory()
        elif user_input == "4":
            print("Goodbye!")
            break
        elif user_input == "calculate":
            calculator()
        elif user_input == "exit":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# run program
main()