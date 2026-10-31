def count_words(text):
    return len(text.split())


print(f'count_words("Python   оқу   қызықты") -> {count_words("Python   оқу   қызықты")}')
print(f'count_words("Сәлем әлем") -> {count_words("Сәлем әлем")}')
print(f'count_words("") -> {count_words("")}')
