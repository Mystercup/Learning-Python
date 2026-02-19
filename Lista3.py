Conta = int(input("Valor Da Conta: "))
Pess = int(input("Quantidade de Pessoas: "))


if Conta > 150 and Pess > 4:
    print("Desconto de 10% !")
elif Conta > 150 and Pess <= 4:
    print("Desconto de 5%")
else:
    print("Não há desconto")