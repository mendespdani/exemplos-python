import os
os.system("cls")


numero01 = float(input("digite um numero: "))
numero02 = float(input("digite um numero: "))
operador = input("digite uma operacao (+ - * /): ")

if(operador == "+"):
    resultado = numero01 + numero02

elif(operador == "-"):
    resultado = numero01 - numero02

elif(operador == "*"):
    resultado = numero01 * numero02

elif(operador == "/"):
    resultado = numero01 / numero02


print("o resultado e: ", resultado)

