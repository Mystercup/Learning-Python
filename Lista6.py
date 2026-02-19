# 6. O programa sorteia uma letra do alfabeto (de A a Z) e o usuário tem duas tentativas para
# adivinhar qual foi. Ao fim, mostre se ele acertou e qual era a letra sorteada. (Não use laços
# de repetição.)
import random
import string
Letras = ("a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z")

Ran = random.choice(Letras)

Ltr = str(input("escreva a letra , em minúsculo, que você acha que foi sorteada: "))


if Ltr == Ran:
    print("Letra correta !")
else:
    A = str(input("letra errada,tente novamente: "))
    if A == Ran:
        print("correto !")
    else:
        print("errado a letra erá:", Ran)
    