#funcion determinar si Capitan América está en lista
def buscar_superheroe(lista_superheroes, indice, nombre_superheroe):
    if indice >= len(lista_superheroes):
        return False
    if lista_superheroes[indice] == nombre_superheroe:
        return True
    return buscar_superheroe(lista_superheroes, indice + 1, nombre_superheroe)


#funcion listar superheroes
def listar_superheroes(lista_superheroes, indice):
    if indice >= len(lista_superheroes):
        return
    print(lista_superheroes[indice])

    listar_superheroes(lista_superheroes, indice + 1)

lista_heroes = [
    "Iron Man" ,"Capitán América", "Thor", "Hulk", "black Widow", "Hawkeye", "Spider-Man", "Doctor Strange", "Ant-Man", "Wolverine",
    "Black Panther", "Groot", "Gamora", "Star-Lord", "Drax"
]

nombre_a_buscar = "Capitán América"

if buscar_superheroe(lista_heroes, 0, nombre_a_buscar):
    print(f"El personaje '{nombre_a_buscar}' si está en la lista.")
else:
    print(f"el personaj '{nombre_a_buscar}' no está en la lista.")

print("\nListado de los superhéroes: ")
listar_superheroes(lista_heroes, 0)