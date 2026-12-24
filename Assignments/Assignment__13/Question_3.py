def Checkperfect(A):
    Sum = 0
    
    for i in range(1,A):
        if A % i == 0:
            Sum = Sum + i
        else:
            pass

    return Sum
            
def main():

    No = int(input('Enter a value: '))

    Result = Checkperfect(No)

    if Result == No:
        print("Perfect Number")
    else:
        print("Not a Perfect number")
        
if __name__ == "__main__":
    main()
