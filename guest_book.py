filename = 'guest_book.txt'

print("Enter 'q' to quit.")

while True:
    name = input("What's your name? ")
    if name == 'q':
        break

    print(f"Hello, {name.title()}! Welcome to the party.")

    with open(filename, 'a') as file_object:
        file_object.write(f"{name.title()} visited.\n")
