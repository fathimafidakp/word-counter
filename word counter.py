def count_words(sentence):
    
    characters = len(sentence)


    words = len(sentence.split())

    
    vowels = "aeiouAEIOU"
    vowel_count = 0
    for ch in sentence:
        if ch in vowels:
            vowel_count += 1

    return characters, words, vowel_count



sentence = input("Enter a sentence: ")

characters, words, vowels = count_words(sentence)

print("\n----- RESULT -----")
print("Sentence :", sentence)
print("Characters:", characters)
print("Words     :", words)
print("Vowels    :", vowels)
print("------------------")
