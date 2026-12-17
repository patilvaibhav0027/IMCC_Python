# 13/10/2026 ASSIGNMENT IN CLASS

#  1 Write a program to read a file and count how many vowels are present in its content.
# Open the file in read mode
file = open("sample.txt", "r")

# Read the file content
content = file.read()

count = 0 # Initialize vowel count as zero

# Count vowels
for ch in content:
    if ch.lower() in "aeiou":
        count += 1

# Display the result
print("Total number of vowels:", count)

# Close the file
file.close()