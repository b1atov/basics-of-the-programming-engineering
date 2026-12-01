def shorten(text):
    while True:
        left = text.rfind('(')
        if left == -1:
            break
        right = text.find(')', left)
        if right == -1:
            break
        text = text[:left] + text[right + 1:]
        print(text)

    text = ' '.join(text.split())
    print(text)

    for mark in '.,!?;:':
        text = text.replace(' ' + mark, mark)
    return text


text = input()
print(shorten(text))