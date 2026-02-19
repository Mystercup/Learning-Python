Num1 = int(input("Escreva o primeiro número: "))
Num2 = int(input("Escreva o segundo número: "))
Num3 = int(input("Escreva o terceiro número: "))

if Num1 == Num2 and Num2 != Num3:
    print("O Terceiro Número inserido :",Num3,", é o diferente")
elif Num1 == Num3 and Num3 != Num2:
    print("O Segundo Número inserido :",Num2,", é o diferente")
elif Num2 == Num3 and Num3 != Num1 :
    print("O Primeiro Número inserido :",Num1,", é o diferente")
elif Num1 != Num2 and Num2 != Num3:
    print("Todos são diferentes")
else:
    print("Todos os número são iguais")




    