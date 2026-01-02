def get_num_words(text):
    words = text.split()
    return len(words)

def get_char_count(text):
    dictionary = {}
    for char in text:
        char = char.lower()
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1
    return dictionary

def sort_on(items):
    return items["num"]

def sort_char_count(dictionary):
    # Each dictionary should have two key-value pairs: one for the character itself and one for that character's count (e.g. {"char": "b", "num": 4868}).
    sorted_dict = []
    for char, count in dictionary.items():
        if char.isalpha():
            sorted_dict.append({"char": char, "num": count})
    sorted_dict.sort(reverse=True, key=sort_on)
    return sorted_dict