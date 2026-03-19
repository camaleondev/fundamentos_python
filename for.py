# palabra  = "Python"

# for letra in palabra:
#     print(letra)

# frutas = ["manzana", "banana", "naranja"]
# for fruta in frutas:
#     if fruta == "banana":
#         break
#     print(fruta)

# frutas = ["manzana", "banana", "naranja"]
# for fruta in frutas:
#     if fruta == "banana":
#         continue
#     print(fruta)
# else:
#     print("El bucle ha terminado sin interrupciones.")  

# print("______________________")
# for i in range(5):
#     print(i)

# for i in range(2, 10, 2):
#     print(i)

adjetivos = ["rápido", "fuerte", "inteligente"]
sustantivos = ["león", "tigre", "elefante"]

for adjetivo in adjetivos:
    for sustantivo in sustantivos:
        print(f"{sustantivo} {adjetivo}")   