# 13/10/2026 ASSIGNMENT IN CLASS

# 3 Take a sentence from the user, split it into words, and store them in a list. Print the longest word.
# Take a sentence from the user
sentence = input("Enter a sentence: ")

# Split the sentence into words
words = sentence.split()

# Find the longest word
longest = max(words, key=len)

# Display the result
print("List of words:", words)
print("Longest word:", longest)