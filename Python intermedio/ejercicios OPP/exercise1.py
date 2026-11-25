# import math

# class Circle:

#     def __init__(self, radius):
#         self.radius = radius

        
#     def get_area(self):
#         area = math.pi * (self.radius**2)
#         return area


# my_circle = Circle(2)
# area = my_circle.get_area()
# print(f'Area is: {area}')

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return math.pi * (self.radius ** 2)

# Menú para elegir el ejercicio
print("--- MENÚ DE EJERCICIOS ---")
print("1. Ejercicio 1 (Área del círculo)")
print("2. Ejercicio 2")

opcion = input("Elige una opción (1 o 2): ")

if opcion == "1":
    my_circle = Circle(1)
    area = my_circle.get_area()
    print(f"Area is: {area}")
elif opcion == "2":
    print("Ejecutando Ejercicio 2...")
else:
    print("Opción no válida")