def DisplayEven(A):
    for i in range(1,(A+1)):
        if i % 2 == 0:
            print(i)

def main():
    No = int(input("enter the number : "))

    Result = DisplayEven(No)

if __name__ == "__main__":
    main()
