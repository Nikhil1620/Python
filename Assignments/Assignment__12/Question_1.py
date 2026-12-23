def CheckVowel(A, vowels):

    for i in range(len(vowels)):
        if A == vowels[i]:
            return True
    
    return False

def main():
    Letter = (input("Enter the letter : "))

    List = ["A","E","I","O","U","a","e","i","o","u"]

    Result = CheckVowel(Letter,List)

    if Result == True:
        print("Vowel")
    else:
        print("Not Vowel")

if __name__ == "__main__":
    main()
