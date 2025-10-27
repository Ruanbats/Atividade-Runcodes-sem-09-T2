def data(d):
    dia = int(d[0:2])
    mes = int(d[2:4])
    ano = int(d[4:])
    bi = (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0)
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        m_d = 31
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        m_d = 30
    elif mes == 2:
        m_d = 29 if bi else 28 
    else:
        m_d = 0
    if mes < 1 or mes > 12:
        msg = "A data é inválida"
    elif dia < 1 or dia > m_d:
        msg = "A data é inválida"
    else:
        msg = "A data é válida"
    return msg

def main():
    #Entrada de dados
    print("Digite uma data no formado DDMMAAA, e descubra se é uma data válida:")
    d = input()

    #Processamento
    dat = data(d)

    #Saida de dados
    print(dat)

if __name__ == '__main__':
    main()
