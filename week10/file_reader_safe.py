try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: The file 'data.txt' was not found.")
except PermissionError:
    print("Error: You do not have permission to read this file.")
    #ISM