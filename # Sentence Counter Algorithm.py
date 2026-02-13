# Sentence Counter Algorithm - Character by Character

# Initialize counters
char_count = 0
word_count = 1  # start at 1 assuming at least one word
vowel_count = 0

# Read the sentence from the user
sentence = input("Enter a sentence ending with a point: ")

# Process each character
for c in sentence:
    char_count += 1  # count every character including spaces 

    # Count words (assuming words separated by single space)
    if c == ' ':
        word_count += 1

    # Count vowels 
    if c.lower() in 'aeiou':
        vowel_count += 1

# Display results
print("\n--- Sentence Analysis ---")
print("Total characters:", char_count)
print("Total words:", word_count)
print("Total vowels:", vowel_count)



