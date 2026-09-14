# Exercício: Tabuada


# ...implemente a tabuada aqui...
def tabuada(n):
    for x in range(1, 11):
        # O :>2 no x alinha os números da esquerda
        print(f"{n} x {x:>2} = {n * x:>2}")


num = None
# num = int(input("Tabuada do número: "))
if not num:
    num = 7

tabuada(num)
