"""En Python, la entrada de datos por parte del usuario se gestiona principalmente con
 la función integrada input(). Esta función detiene la ejecución del programa y espera 
 a que el usuario escriba algo en la terminal y presione Enter.Regla de oro de input()
 Siempre devuelve texto: Todo lo que el usuario escriba a través de input()
  será capturado como una cadena de texto (tipo str), incluso si escribe números.
  Cómo Capturar Diferentes Tipos de DatosPara realizar operaciones matemáticas o
   lógicas con los datos ingresados, debes convertir el texto al tipo de dato correcto 
   usando funciones de conversión (int, float, bool)."""


testo=input("ingrese una palabra  ")

entero=int(input("ingrese un valor entero  "))
flotante=float(input("ingrese un valor decimal  "))
booleano=bool(input("true  "))

booleano=1>2

print(booleano)
print()
# Convertimos el texto ingresado a un número con decimales
precio = float(input("Introduce el precio del producto: "))
total = precio * 1.16  # Calculamos con el 16% de impuesto
print(f"El precio total con impuestos es: {total}")
