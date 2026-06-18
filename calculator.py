n1 = int(input("what is ur first number?"))

while True:
    operation = input("\n + \n- \n* \n/ \n select an operator")
    n2 = int(input("\nwhat isur second number?"))

    def calculation(n1, n2):
        if operation == "+":
            return n1+n2
        if operation == "-":
            return n1-n2
        if operation == "*":
            return n1*n2
        if operation == "/":
            return n1/n2
        else:
            return "invalid operation freak!!"
    result = calculation(n1,n2)
    print(f"your final answer is {result}")

    again = input(f"\n Type 'y' to continue calculating with the previous answer {result} or type 'n' to start again or type 'e' to exit the calculator...\n").lower()

    if again == "y":
        n1 = result
    elif again == "n":
        print("\n"*100)
        n1 = int(input("what is ur first number?"))
    elif again == "e":
        print("bye looser!!")
        break
    else:
        print("don't you know how to type kid?! invalid for processing! EXITING...")
        break


    
   


