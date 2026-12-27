
def Display(A):

    for i in range(1,A+1):
        for j in range(1,i+1):
            print(j, end = " ")
        print()
        
        

def main():
    No = int(input('Enter a value: '))

    Display(No)
    

if __name__ == "__main__":
    main()
