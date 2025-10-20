import random


def calculator():
	a = int(input('Primer número: '))
	b = int(input('Segundo número: '))
	op = input('Operación (+, -, *, /): ').strip()
	if op == '+':
		print('Resultado:', a + b)
	elif op == '-':
		print('Resultado:', a - b)
	elif op == '*':
		print('Resultado:', a * b)
	elif op == '/':
		if b == 0:
			print('Error: división por cero')
		else:
			print('Resultado:', a / b)
	else:
		print('Operación no válida')


def guessing_game():
	secret = random.randint(1, 10)
	print('Adivina el número entre 1 y 10')
	while True:
		guess = int(input('Tu intento: '))
		if guess == secret:
			print('¡Correcto!')
			break
		elif guess < secret:
			print('Mayor')
		else:
			print('Menor')


def main():
	print('1) Calculadora')
	print('2) Adivinanza')
	choice = input('Elige 1 o 2: ').strip()
	if choice == '1':
		calculator()
	elif choice == '2':
		guessing_game()
	else:
		print('Opción no válida')


if __name__ == '__main__':
	main()

