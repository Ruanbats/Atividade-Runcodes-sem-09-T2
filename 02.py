def num(n):
    numeros = {0: "zero", 1: "uma", 2: "duas", 3: "três", 4: "quatro",
               5: "cinco", 6: "seis", 7: "sete", 8: "oito", 9: "nove"}
    if 0 <= n < 1000:
        c = n // 100
        d = (n % 100) // 10
        u = n % 10
        partes = []
        if c > 0:
            if c == 1:
                partes.append("uma centena")
            else:
                partes.append(f"{numeros[c]} centenas")
        if d > 0:
            if d == 1:
                partes.append("uma dezena")
            else:
                partes.append(f"{numeros[d]} dezenas")
        if u > 0:
            if u == 1:
                partes.append("uma unidade")
            else:
                partes.append(f"{numeros[u]} unidades")
        if len(partes) == 0:
            frase = "Zero unidades."
        elif len(partes) == 1:
            frase = partes[0] + "."
        elif len(partes) == 2:
            frase = partes[0] + " e " + partes[1] + "."
        else:
            frase = f"{partes[0]}, {partes[1]} e {partes[2]}."
        return frase

def main():
    #Entrada de dados
    print("Digite um número inteiro menor que 1000, para descobrir por extenso a quantidade de centenas, dezenas e unidades do número lido:")
    n = int(input())

    #Processamento
    frase = num(n)

    #Saida de dados
    print(frase)

if __name__ == '__main__':
    main()
