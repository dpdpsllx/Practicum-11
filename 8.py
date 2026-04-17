def sortstring(s):
    """Сортирует символы строки и возвращает новую строку."""
    chars = list(s)
    chars.sort()             
    return ''.join(chars)    


def main():
    s = input()              
    result = sort_string(s)  
    print(result)            


if __name__ == "__main__":
    main()
