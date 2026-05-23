# 1

def numero_entero() -> int:
    entero = int(input("ingrese un numero entero: "))

    return entero

resultado = numero_entero()

print(resultado)

# 2

def numero_flotante() -> float:
    flotante = float(input("ingrese un numero flotante: "))

    return flotante

resultado = numero_flotante()

print(resultado)

# 3

def cadena() -> str:
    cadena = input("ingrese una cadena : ")

    return cadena

resultado = cadena()

print(resultado)

# 4

def area_rectangulo(x,y) -> float:
    area = x * y

    return area

resultado = area_rectangulo(2,3)

print(resultado)

# 5

def area_circulo(x) -> float:
    area = 3.14 * (x ** 2)

    return area

resultado = area_circulo(2)

print(resultado)

# 6

def par_impar(x):

    if x % 2 == 0:
         print("es par")
    else:
         print("es impar")

resultado = par_impar(6)

# 7 

def par_impar(x) -> bool:

    if x % 2 == 0:
         return True
    else:
         return False

resultado = par_impar(3)

print(resultado)

# 8

def maximo(x, y, z):
    if x > y and x > z:
        return x
    elif y > x and y > z:
        return y
    else:
        return z


resultado = maximo(10, 8, 3)

print(resultado)

# 9

def potencia(x,y) -> int:
    potencia = x ** y

    return potencia

resultado = potencia(2,3)

print(resultado)

# 10

def es_primo(x) -> bool:
     if x <= 1:
        return False
     
     for i in range(2, x):
         if x % i == 0:
            return False
    
     return True 

resultado = es_primo(13)

print(resultado)

# 12

def tabla_multiplicar(x, y, z):
    for i in range(y, z + 1):
        print(x, "x", i, "=", x * i)

resultado = tabla_multiplicar(2,1,10)

print(resultado)

# 13

def numero_entero() -> int:

    while True:

        entero = input("ingrese un numero: ")

        if entero.isdigit():
            return int(entero)
        else:
            print("Error. Ingrese un número entero válido.")

resultado = numero_entero()

print(resultado)

def numero_flotante() -> float:
    while True:

        flotante = input("Ingrese un número: ")

        if flotante.replace(".", "", 1).isdigit():
            return float(flotante)
        else:
            print("Error. Ingrese un número flotante válido.")


resultado = numero_flotante()

print(resultado)

def cadena() -> str:
    while True:

        cadena = input("ingrese una cadena: ")

        if cadena != "":
            return cadena
        else:
            print("Error. La cadena no puede estar vacía.")


resultado = cadena()

print(resultado)