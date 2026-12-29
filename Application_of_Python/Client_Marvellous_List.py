import Marvellous_List

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = Marvellous_List.Sumation(Data)

    print("The Addition is : ", Result)

if __name__ == "__main__":
    main()