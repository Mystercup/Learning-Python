Idade = int(input("Insira sua Idade: "))
Xp = int(input("Insira quantos anos de experiência você possui: "))

if Xp > 5:
    print("Baixo Risco")
elif Idade < 18 or Xp < 1:
    print("Alto Risco")
elif Idade >= 18 and Idade <= 60 or Xp >= 1 and Xp <= 5:
    print("Risco Médio")    