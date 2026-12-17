# 13/10/2026 ASSIGNMENT IN CLASS

# 4 Read a file, split its content into words, and store them in a list.
# a)  Print the total number of words.
# b)  Print all unique words.

# Open the file in read mode
file = open("sample.txt", "r")

# Read the file content
content = file.read()

# Split content into words and store in a list
words = content.split()

# a) Print total number of words
print("Total number of words:", len(words))

# b) Print all unique words
unique_words = set(words)
print("Unique words:", unique_words)

# Close the file
file.close()