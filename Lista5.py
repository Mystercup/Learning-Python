tip = int(input("Escreva 1 para carro, 2 para moto ou 3 para Outro: "))
Hr = int(input("indique sua permanência em horas: "))

if tip == 1:
    print( 5 * Hr,"Reais")
elif tip == 2:
    print( 3 * Hr,"Reais")
elif tip == 3:
    print( 7 * Hr,"Reais")
else:
    print(" por favor insira um número válido")
