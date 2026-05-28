value = input().lower()

match value:
    case 'e':
        print("Early Bird")
    case 'd':
        print("Discount")
    case 'v':
        print("VIP")
    case 's':
        print("Standard")
    case 'c':
        print("Child")
    case _:
        print("Invalid") 