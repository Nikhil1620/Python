def Display(A):

    if (A >= 75):
        print("Distinction")
    elif (A >= 60):
        print("First Class")
    elif (A >= 50):
        print("Second Class")
    else:
        print("Fail")\
        
def main():
    No = int(input('Enter a value: '))

    Display(No)

    
if __name__ == "__main__":
    main()
