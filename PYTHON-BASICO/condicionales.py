"""Las estructuras condicionales en Python permiten ejecutar diferentes bloques de código según si una condición 
es verdadera (True) o falsa (False). Python utiliza la indentación (cuatro espacios)
 para delimitar estos bloques.Las 3 Estructuras Condicionalesif: Evalúa una condición 
 inicial. Si es verdadera, ejecuta el código interno.elif (abreviatura de else if):
  Evalúa una nueva condición si las anteriores fueron falsas. Puedes usar tantos como 
  necesites.else: Ejecuta un bloque de código por defecto si ninguna de las condiciones
   anteriores se cumplió."""


   # Definición de variables
puntaje = 85

# Estructura condicional completa
if puntaje >= 90:
    print("Calificación: Excelente")
elif puntaje >= 70:
    print("Calificación: Aprobado")
else:
    print("Calificación: Reprobado")

# El resultado en consola será: Calificación: Aprobado
