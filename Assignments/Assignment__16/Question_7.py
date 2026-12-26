def Divisible(A):
    return A % 5 == 0
          
def main():
    No = int(input('Enter a value: '))

    print(Divisible(No))
   
if __name__ == "__main__":
    main()
