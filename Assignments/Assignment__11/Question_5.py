def Display(A):
    Ans = 0
    B = A
    
    while A != 0:
        Digit = A % 10
        Ans = (Ans * 10) + Digit
        A = A // 10
    
    return Ans == B
    
def main():
    No = int(input("Enter the number : "))

    Result = Display(No)

    if Result == True:
        print("It is palindrome")
    else:
        print("It is not palindrome")
   

if __name__ == "__main__":
    main()
