"""Desarrollar un programa que determine la edad de un usuario,
dicho programa debe solicitar el año de nacimiento y, año actual
 debe mostrar el resultado """

  #    formula = año actual-año_nac

print("Sistema para calcular edad")
print()
nombre=input("Hola, por favor ingresa tu nombre :")
año_nac=int(input("ingrese  año de nacimiento :"))
año_actual=int(input("ingrese  año actual :"))

res=año_actual - año_nac

print(nombre+" Tu edad es :", res)

