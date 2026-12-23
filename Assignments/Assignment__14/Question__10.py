
Maximum = lambda A,B,C: max(A,B,C)     #Inbuild function

def main():
    No1 = int(input('Enter a value 1 : '))
    No2 = int(input('Enter a value 2: '))
    No3 = int(input('Enter a value 3: '))

    Result = Maximum(No1,No2,No3)

    print("The largest number is ",Result)
    
    
if __name__ == "__main__":
    main()
