
def Display(A):

    for i in range(0,A):
        for j in range(i,A):
            print("*", end = " ")
        print()
        

def main():
    No = int(input('Enter a value: '))

    Display(No)
    

if __name__ == "__main__":
    main()
