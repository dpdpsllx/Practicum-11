lst = list(map(int, input().split()))
comand = input()

direction = comand[0]
#чисдо в сдвиге
sdvig = int(comand[1:])

n = len(lst)
#если больше самого списка
sdvig = sdvig % n

if direction == "R":
    lst = lst[-sdvig:] + lst[:-sdvig]
else:  
    lst = lst[sdvig:] + lst[:sdvig]
print(lst)
