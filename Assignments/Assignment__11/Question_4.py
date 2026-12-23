def Display(A):
    Ans = 0

    while A != 0:
        Digit = A % 10
        Ans = (Ans * 10) + Digit
        A = A // 10
    print(Ans)
    
def main():
    No = int(input("Enter the number : "))

    Display(No)
    

if __name__ == "__main__":
    main()
