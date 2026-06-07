"""Desarrollar un programa que calcule el promedio de notas de estudiante,
el programa debe pedir las cantidad de materia cursada y, debe mostrar si aprobo o no."""

print("Sistema para calcular el promedio de notas")

nombre=input("para iniciar dime tu nombre :")

matematicas=float(input(nombre+" ingresa nota de matematicas :"))
programacion=float(input(nombre+" ingresa nota de programacion :"))
logica=float(input(nombre+" ingresa nota de logica :"))
calculo=float(input(nombre+" ingresa nota de calculo :"))

promedio=(matematicas+programacion+logica+calculo)/4

if promedio>=9.5:
    print(nombre+' Felicitaciones "APROBASTE" con promedio de :',round(promedio ,2))

else:
    print(nombre+' Lo siento   "REPROBASTE" y tu promedio es :',round(promedio ,2))

print("Fin.")





