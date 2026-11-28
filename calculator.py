def add(n1, n2):
    return n1+n2

def subs(n1,n2):
    return n1-n2

def mul(n1,n2):
    return n1*n2

def div(n1,n2):
    return n1/n2

def calculator():
    while True:
        print(" 1. Add\n 2. Substract\n 3. Multiply\n 4. Divide\n 5. Exit")
        choice = input("Enter Operation number: ")
        if choice=='5':
            print("Turning off")
            break
        if choice in {'1','2','3','4'}:
            try:
                n1 = float(input("Enter the first value: "))
                n2 = float(input("Enter the second value: "))

            except ValueError:
                print("Invalid input")
                continue
            if choice == '1':
                print(f"{n1}+{n2} = {add(n1,n2)}")
            elif choice == '2':
                print(f"{n1}-{n2} = {subs(n1,n2)}")
            elif choice == '3':
                print(f"{n1}*{n2} = {mul(n1,n2)}")
            else:
                print(f"{n1}/{n2} = {div(n1,n2)}")
        else:
            print("Invalid input")
            continue

calculator()        