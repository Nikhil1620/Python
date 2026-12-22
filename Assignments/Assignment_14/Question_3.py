# Question-1
Maximum = lambda A,B: (A < B) == 0

def main():
    No1 = int(input('Enter a value 1: '))
    No2 = int(input('Enter a value 2: '))

    Result = Maximum(No1, No2)

    if Result == True:
        print(No1)
    else:
        print(No2)
    
if __name__ == "__main__":
    main()
