def CheckNum(A):
    
      if A < 0:
          print("Negative Number")
      elif A > 0:
          print("Positive Number")
      else:
            print("Zero")
          
def main():
    No = int(input('Enter a value: '))

    CheckNum(No)
    
if __name__ == "__main__":
    main()
