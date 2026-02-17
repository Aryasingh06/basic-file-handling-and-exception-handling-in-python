# task 1: read a file and handle errors

file_name = "sample.txt"

try:
    with open(file_name, "r") as file:
        print("Reading file content")
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found")            
