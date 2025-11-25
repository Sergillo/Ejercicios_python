from pyfiglet import figlet_format
numero = int(input("Introduzca un numero entero"))
while numero > 0:
    if numero != 0:
        numero = numero.figlet_format
        print(numero, "Finalizado")