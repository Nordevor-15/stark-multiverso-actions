# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Asgard": ["Thor", "Loki", "Heimdall"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Anciano"]
}

def obtener_heroes(universo):
    return universos.get(universo, [])

def contar_heroes(universo):
    return len(obtener_heroes(universo))

def agregar_heroe(universo, heroe):
    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]

def existe_heroe(universo, heroe):
    return heroe in obtener_heroes(universo)

# Eliminar un héroe de un universo
def eliminar_heroe(universo, heroe):
    if existe_heroe(universo, heroe):
        universos[universo].remove(heroe)
        return True

    return False

if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")