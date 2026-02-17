def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    count_characters = {}
    for char in text:
        if char.lower() in count_characters:
            count_characters[char.lower()] += 1
        else:
            count_characters[char.lower()] = 1
    return count_characters

def sorted_list(dictionary):
    items = []
    for char in dictionary:
        items.append({"char": char, "num": dictionary[char]})
    def sort_key(item):
        return item['num']
    items.sort(key=sort_key, reverse=True)   
    return items

