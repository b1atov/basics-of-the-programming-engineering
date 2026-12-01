def abbreviation(text):
    result = ''
    for word in text.split():
        if len(word) >= 3:
            result += word[0].upper()
    return result


text = input()
print(abbreviation(text))