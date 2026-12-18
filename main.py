print("=== CALCULADORA ===")
print("1 - Adição" + "\n2 - Subtração" + "\n3 - Multiplicação" + "\n4 - Divisão")

continuar = "s" # declarando a variavel verdadeira para usar no segundo bloco como esse valor

while continuar == "s": # declarando condicao de repeticao com o ciclo inteiro dentro

	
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

#saber se o usuario quer continuar se sim vai rodar o while novamente 
	continuar = input("Deseja fazer outra operação (s/n): ")

print("Calculadora encerrada.") #como ele está fora do while, só vai ser impresso quando usar n



