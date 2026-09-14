# Exercício: Manipulador de Arquivos

# ...implemente manipulação de arquivos aqui...
with open("requirements.txt", "r", encoding="cp1252") as arquivo:
    for linha in arquivo:
        print(linha)
#  conteudo = arquivo.read()
#  print(conteudo)
