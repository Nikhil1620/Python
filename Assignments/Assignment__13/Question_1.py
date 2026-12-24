
def Area(A,B):
    ANS = 0
    ANS = A*B
    return ANS
    
def main():

    Length = int(input("Enter the length : "))
    Width = int(input("Enter the width : "))

    Result = Area(Length,Width)

    print("The area of the rectangle is :",Result,"sq. unit")

if __name__ == "__main__":
    main()
