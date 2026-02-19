# Uma escola está avaliando se um aluno poderá participar de uma competição de robótica.
# Para ser elegível, o aluno deve ter nota média maior ou igual a 7.0 e presença mínima de
# 75%. Peça esses dados ao usuário e informe se o aluno está apto a participar da competição
# ou não. Caso não esteja, indique qual critério não foi atendido

nt = int(input(" isnira qual foi sua nota média: "))
pr = int(input(" insira a porcentagem da sua presença: "))

if nt < 7 and pr < 75:
    A = str("sua nota e sua presença")
elif nt < 7:
    A = str("sua nota ")
elif pr < 75:
    A = str("sua presença")


if nt >= 7 and pr >= 75:
    print("você pode participar !")
else:
    print("você não pode participar! o critério não atendido foi/foram : ", A )
    