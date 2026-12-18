print("=== CALCULADORA ===")
print("1 - Adição" + "\n2 - Subtração" + "\n3 - Multiplicação" + "\n4 - Divisão")

continuar = "s"

while continuar == "s":

	
	operacao = int(input("Qual operação você quer realizar: "))

	numero1 = float(input("Qual o primeiro número: "))
	numero2 = float(input("Qual o segundo número: "))

	if operacao == 1 :
		result = numero1+numero2
		print(f"Resultado: {result}")

	elif operacao == 2:
		result = numero1-numero2
		print(f"Resultado: {result}") 

	elif operacao == 3:
		result = numero1 * numero2
		print(f"Resultado: {result}")

	elif operacao == 4:
		if numero2 == 0:
        		print("Não é possível dividir por zero.")
 
		else:
			result = numero1 / numero2
			print(f"Resultado: {result}") 

	else:
		print("Operação inválida.")

	continuar = input("Deseja fazer outra operação (s/n): ")

print("Calculadora encerrada.")
