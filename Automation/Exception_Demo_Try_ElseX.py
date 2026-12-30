
def main():
    Ans = 0

    try:
        print("Enter first number : ")
        No1 = int(input())

        print("Enter Second number : ")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError:
        print("Unable to Divide by Zero")

    except ValueError:
        print("Unable to divide with non integer")

    else:
        print("Division is : ",Ans)

    finally:
        print("Inside Finally block")

if __name__ == "__main__":
    main()