# Sentence Analysis Using Functions

import string

def analyze_sentence(sentence):

    # Remove punctuation and convert to lowercase
    sentence = sentence.translate(
        str.maketrans("", "", string.punctuation)
    ).lower()

    # Split sentence into words
    words = sentence.split()

    # Count total words
    total_words = len(words)

    # Find longest word
    if total_words == 0:
        return 0, "None", {}

    longest_word = max(words, key=len)

    # Count word frequency
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return total_words, longest_word, word_count


# Get sentence from user
sentence = input("Enter a sentence: ")

# Call the function
total, longest, frequency = analyze_sentence(sentence)

# Display results
print("\n===== SENTENCE ANALYSIS =====")

print("Total number of words:", total)

print("Longest word:", longest)

print("Word frequency:")

for word, count in frequency.items():
    print(word, ":", count)
