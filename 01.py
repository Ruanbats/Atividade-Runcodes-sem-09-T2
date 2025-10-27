def dia(n):
    if n == 1:
        msg = "domingo"
    elif n == 2:
        msg = "segunda-feira"
    elif n == 3:
        msg = "terça-feira"
    elif n == 4:
        msg = "quarta-feira"
    elif n == 5:
        msg = "quinta-feira"
    elif n == 6:
        msg = "sexta-feira"
    elif n == 7:
        msg = "sábado"
    else:
        msg = "valor inválido"
    return msg

def main():
    #Entrada de dados
    print("Digite um número inteiro, para descobrir o dia da semana correspondente:")
    d = int(input())

    #Processamento
    msg = dia(d)

    #Saida de dados
    print(msg)

if __name__ == '__main__':
    main()
