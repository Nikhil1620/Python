def Binary(No):
    Binary = ""

    while No > 0:
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2

    return Binary


def main():

    No = int(input('Enter a value: '))

    Result = Binary(No)

    print("Binary equivalent:", Result)


if __name__ == "__main__":
    main()
