# Task 2: Write and Append Data to a File

file_name = "output.txt"

# write data to file
text = input("Enter text to write to the file: ")
with open(file_name, "w") as file:
    file.write(text + "\n")

print("Data successfully written to output.txt.")

# append data
more_text = input("Enter additional text to append: ")
with open(file_name, "a") as file:
    file.write(more_text + "\n")

print("Data successfully appended.")

# read final content
print("\nFinal content of output.txt:")
with open(file_name, "r") as file:
    print(file.read())