def count_words(sentence):
    # Count characters
    num_chars = len(sentence)

    # Count words
    words = sentence.split()
    num_words = len(words)

    # Count vowels
    vowels = "aeiouAEIOU"
    num_vowels = 0
    for ch in sentence:
        if ch in vowels:
            num_vowels += 1

    return num_chars, num_words, num_vowels


# Main program
sentence = input("Enter a sentence: ")

chars, words, vowels = count_words(sentence)

print("\n--- Result ---")
print("Characters:", chars)
print("Words:", words)
print("Vowels:", vowels)
print("--------------")
