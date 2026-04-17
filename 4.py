s = input()

for characters in ".,!?;:":
    s = s.replace( characters, "")

words = s.split()

uniquewords = []
for word in words:
    if word not in uniquewords:
        uniquewords.append(word)

print(unique_words)
