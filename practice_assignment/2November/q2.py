# 13/10/2026 ASSIGNMENT IN CLASS

# 2 Read all lines from a file into a list. Print the total number of lines and display the 2nd and 4th line.
# Open the file in read mode
file = open("sample.txt", "r")

# Read all lines into a list
lines = file.readlines()

# Print total number of lines
print("Total number of lines:", len(lines))

# Display the 2nd line
if len(lines) >= 2:
    print("Second line:", lines[1])
else:
    print("Second line does not exist")

# Display the 4th line
if len(lines) >= 4:
    print("Fourth line:", lines[3])
else:
    print("Fourth line does not exist")

# Close the file
file.close()