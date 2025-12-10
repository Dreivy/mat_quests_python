import random
num1 = random.randint(1, 10)
num2 = random.randint(1, 10)

print(f"Qual o resultado de {num1} + {num2}? ")
resposta = int(input())
if resposta == num1 + num2:
  print("Resposta Certa!!!")