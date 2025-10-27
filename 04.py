def qnt(mo, ma):
    if mo <= 5:
        v_mo = 2.50
    else:
        v_mo = 2.20
    if ma <= 5:
        v_ma = 1.80
    else:
        v_ma = 1.50
    valor_morangos = mo * v_mo
    valor_macas = ma * v_ma
    total = valor_morangos + valor_macas
    peso_t = mo + ma
    if peso_t > 8 or total > 25:
        total *= 0.90
    return f"O valor a ser pago pelo cliente é igual à {total:.2f} R$"

def main():
    #Entrada de dados
    print("Digite a quantidade de morangos em quilogramas(Kg):")
    mo = float(input().strip("KG, kg"))
    print("Digite a quantidade de maçãs em quilogramas(Kg):")
    ma = float(input().strip("KG, kg"))

    #Processamento
    valor = qnt(mo, ma)

    #Saida de dados
    print(valor)

if __name__ == '__main__':
    main()
