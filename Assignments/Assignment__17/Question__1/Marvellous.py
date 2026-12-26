
from Arithmetic import *


def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    print("The addition is : ",Addition(No1,No2))
    print("The substraction is : ",Substraction(No1,No2))
    print("The multiplication is : ",Multiplication(No1,No2))
    print("The division is : ",Division(No1,No2))

if __name__ == "__main__":
    main()