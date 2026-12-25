import string

def analyze_sentence(sentence):
    words = sentence.lower().split()
    clean_words = [word.strip(string.punctuation) for word in words]
    clean_words = [word for word in clean_words if word]

    word_count = len(clean_words)

    if word_count > 0:
        longest_word = max(clean_words, key=len)
    else:
        longest_word = ""

    word_frequency = {}
    for word in clean_words:
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    return word_count, longest_word, word_frequency

sentence = input("Enter a sentence: ")
count, longest, frequency = analyze_sentence(sentence)

print("Number of words:", count)
print("Longest word:", longest)
print("Word frequency:")
for word, times in frequency.items():
    print(word, ":", times)


