def word_frequency(text):
    frequency = {}
    for word in text.lower().split():
        frequency[word] = frequency.get(word, 0) + 1
    return frequency


print('word_frequency("Python is easy and Python is fun")')
print(f'-> {word_frequency("Python is easy and Python is fun")}')
