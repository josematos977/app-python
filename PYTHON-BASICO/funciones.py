"""Una función en Python es un bloque de código reutilizable que solo se ejecuta cuando es
 llamado. Sirve para organizar, modularizar y evitar la repetición de código en tus
  programas.Sintaxis BásicaPara crear una función se utiliza la palabra reservada def,
   seguida del nombre de la función, paréntesis con o sin parámetros, y dos puntos. 
   El código de la función debe ir indentado."""


def saludo():
    print("Hola a todos")

saludo()




def suma(valor1, valor2):
    print(valor1+valor2)


suma(12, 2)
suma(3,8)
suma(7,9)



def sumando(num_uno, num_dos):
    resultado=num_uno+num_dos
    return resultado

print (sumando(1, 4))