import re

text = input()
# re = '(?<=[.?!])\s+' \s+ поиск 2+ проблов
sentences = re.split(r'(?<=[.?!])\s+', text.strip())

for sentence in sentences:
    print(sentence)

print('Предложений в тексте:', len(sentences))