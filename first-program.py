x = 10
y = 3.14
z = "python"
w = True

print(type(x))
print(type(y))
print(type(z))
print(type(w))

nome = "Ana"
idade = 25
print(f"Olá, {nome}!")
print(f"Você tem, {idade} anos")

valor = 1234.56789
print(f"{valor}")
print(f"{valor:.2f}")
print(f"{valor:.0f}")
print(f"{valor:.4f}")

#calcula media
nomeAluno = "Henrique"
nota1 = 10
nota2 = 9

media = (nota1 + nota2)/2

print(f"A média do aluno {nomeAluno} é: {media:.2f}")

#conversor de temperatura

grausC = 30
grausF = (( grausC * (9/5)) + 32)
print(f"A temperatura em Fahrenheit: {grausF:.2f}")
