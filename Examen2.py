try:
    numero = int(input("Introduce un numero: "))
    while numero > 0:
        for i in range (0,numero,2):
            if i >= numero:
                break
            print(f'Los numeros pares enteros desde {numero} hasta 1 son {i}')
        break
    print("Programa finalizado")
except:
    print("introduzca valores validos")