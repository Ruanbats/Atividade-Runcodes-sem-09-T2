def p(a, b, c, d, e):
    respostas_positivas = [a, b, c, d, e].count('S')
    if respostas_positivas == 2:
        clas = "Suspeito"
    elif 3 <= respostas_positivas <= 4:
        clas = "Cúmplice"
    elif respostas_positivas == 5:
        clas = "Assassino"
    else:
        clas = "Inocente"
    return clas

def main():
    #Entrada de dados
    print('''Realize cinco perguntas para uma pessoa sobre um crime, onde as respostas devem ser "S" para sim e "N" para não.
Para descibrir sua classificação na participação de um crime.''')
    print("1- Telefonou para a vítima? S ou N")
    a = input().strip().upper()
    print("2- Esteve no local do crime? S ou N")
    b = input().strip().upper()
    print("3- Mora perto da vítima? S ou N")
    c = input().strip().upper()
    print("4- Devia para a vítima? S ou N")
    d = input().strip().upper()
    print("5- Já trabalhou com a vítima? S ou N")
    e = input().strip().upper()

    #Processamento
    perguntas = p(a, b, c, d, e)

    #Saida de dados
    print(perguntas)

if __name__ == '__main__':
    main()
