s = input()
for characters in ".,!?;:":
    s = s.replace(characters, "")

words = s.split()

print(words)
