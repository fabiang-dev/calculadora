



numero1 = int(input("Introduce el primer número: "))
numero2 = int(input("Introduce el segundo número: "))

operaciones_posibles = ["+", "-", "*", "/"]

operacion = str(input("Elige una operación: ['+', '-', '*', '/' ]: "))

while operacion not in operaciones_posibles:
    print("Opcion invalida. Elige una opción correcta.")
    operacion = str(input("Elige una operación: ['+', '-', '*', '/' ]: "))


# if operacion == "+":
#     resultado = numero1 + numero2
# elif operacion == "-":
#     resultado = numero1 - numero2
# elif operacion == "*":
#     resultado = numero1 * numero2
# elif operacion == "/":
#     resultado = numero1 / numero2

try:
    resultado = eval(f"{numero1} {operacion} {numero2}")
except ZeroDivisionError:
    print("No se puede dividir por 0")
    resultado = "Infinito"

print(f"{numero1} {operacion} {numero2} = {resultado}")
