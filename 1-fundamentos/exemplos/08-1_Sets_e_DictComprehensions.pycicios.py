"""https://youtu.be/eDWc2xv_t_M?si=H679FOmYHuXE7FdI"""

with open("text.txt", "r") as t:
    text = t.read()
    # print(text)

text2 = "aaaabbbccdeeeeeffffggghhi"


def func1(text):
    """Retornar dict
    dict [char] = quantidade em que char aparece em text"""
    chars = []
    quantidade = []
    dict = {}

    for c in text:
        if not c.isalpha():
            continue

        if not c in chars:
            chars.append(c)
            quantidade.append(1)
        else:
            index = chars.index(c)
            quantidade[index] += 1

            dict[c] = quantidade[index]
    print(50 * "=")
    print(chars)
    print(50 * "=")
    print(quantidade)
    print(50 * "=")
    print(sorted(dict.values(), reverse=True))
    print(50 * "=")


def func2(text):
    return [chars for chars in set(text) if chars.isalpha()]


def func3(text):
    return [(char, text.count(char)) for char in set(text) if char.isalpha()]


def func4(text):
    return "Dict Comprehension", {char: text.count(char) for char in set(text)}


def func5(text: str) -> dict:
    from collections import Counter

    return "collections Counter", Counter(text)


# func1(text)
print(func2(text))
print(50 * "=")
print(func3(text2))
print(50 * "=")
print(f"{func4(text2)[0]}\n{func4(text2)[1]}")
print(50 * "=")
print(f"{func5(text2)[0]}\n{func5(text2)[1]}")
print(50 * "=")
print(f"{type(func5(text2)[1])}")
print(50 * "=")
print(f"{(func5(text2)[1].items())}")
print(50 * "=")
print(f"{func5(text2)[1].copy()}")
print(50 * "=")
print(f"{func5(text2)[1].pop('i')}")
print(10 * "=", "clear()", 10 * "=")
print(f"{func5(text2)[1].clear()}")
print(10 * "=", "popitem()", 10 * "=")
print(f"{func5(text2)[1].popitem()}")
print(50 * "=")

# print(f"{func5(text2)[1].items()}")
# print(f"{func5(text2)[1].items()}")
# print(f"{func5(text2)[1].items()}")
# print(f"{func5(text2)[1].items()}")
