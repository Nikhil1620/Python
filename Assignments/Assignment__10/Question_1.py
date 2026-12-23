def Display(A):
    for i in range(1,11):
        print(i*A)

def main():
    No = int(input("enter the number : "))

    Result = Display(No)
    
if __name__ == "__main__":
    main()
