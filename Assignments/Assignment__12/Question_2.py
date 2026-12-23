def Factors(A):
    for i in range(2,A):
        if A % i == 0:
            print(i)
        else:
            pass
        

def main():
    No = int(input("Enter the number : "))
    
    Factors(No)    

if __name__ == "__main__":
    main()
