from sys import argv

script, filename = argv

print(f"We're going to erase {filename}.")
print("If you don't want that, hit CTRL-C (^C).")
print("If you do want that, hit RETURN.")

input("? ")

print("Opening the file...")
target = open(filename, 'w') # Open the file in write mode

print("Truncating the file. Goodbye!")
target.truncate()  # This erases the file content

print("Now I'm going to ask you for three lines.")

line1 = input("line 1: ")
line2 = input("line 2: ")
line3 = input("line 3: ")

print("I'm going to write these to the file.")

target.write(f"{line1}\n{line2}\n{line3}\n") # Write the lines to the file

print("And finally, we close it.")
target.close() # Close the file to save changes