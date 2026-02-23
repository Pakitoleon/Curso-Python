
var = "!hola mundo¡"
str = var

print (str)

# escribe un programa que almacene una cadena de texto en una variable  "y luego imprima esa variable en la consola.

nombre = input ("¿cual es tu nombre? ") 
print ("!hola " + nombre + "¡")

# escribe un programa que te prehunte tu nombre y y responda por pantalla hola <nombre> donde nombre es el que el usuario haya introducido 

var1 =(3 + 2)
var2 =  (2 * 5)
var3 =  (var1 / var2)
print (var3 * var3)
# mi version del ejerccio, el resultado el 0,25. la version correcta seria:

print (((3 + 2) / (2 * 5)) ** 2)

#version corta del ejercicio anterior, el resultado es el mismo, 0,25.

hora = float(input ("¿cuantas horas trabajas?"))
pago = float(input ("¿cuanto te pagan por hora?"))
cobra = hora * pago
print ("tu sueldo es de ", cobra)

# float se usa para convertir el input a un numero decimal, ya que el input por defecto es una cadena de texto. Esto permite realizar operaciones matematicas con los valores ingresados por el usuario.
# escribe un programa que pregunte al usuario cuantas horas trabaja y cuanto le pagan por hora, y luego imprima su sueldo.