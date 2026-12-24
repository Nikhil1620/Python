
def Area(A,PI = 3.14):
    ANS = 0
    ANS = PI*A*A
    return ANS
    
def main():

    Redius = int(input("Enter the Radius : "))

    Result = Area(Redius)

    print("The area of the Circle is :",Result,"sq. unit")

if __name__ == "__main__":
    main()
