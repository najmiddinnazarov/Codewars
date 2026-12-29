def get_count(sentence):
    counterVowel = 0
    for letter in sentence:
        if (letter in "aoeiu"):
            counterVowel += 1
    return counterVowel
print(get_count("abracadabra"))