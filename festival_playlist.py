def menu():
    print("\n MENU DEL FESTIVAL")
    print("1. Agregar canciones")
    print("2. Ver reportes")
    print("3. Buscar canciones")
    print("4. Playlist recomendada")
    print("5. Salir")


def main():
    nombres = []
    artistas = []
    duraciones = []
    popularidades = []

    while True:
        menu()
        opcion = int(input("Selecciona una opción (1-5): "))
        if opcion == 1:
            print("\n>>> AGREGAR CANCIONES <<<")

            cantidad = int(input("¿Cuántas canciones deseas agregar?: "))

            for i in range(cantidad):
                print(f"\nCanción #{i+1}")
                
                nombre = input("Nombre: ").title()
                artista = input("Artista: ").title()
                duracion = float(input("Duración (min): "))
                pop = int(input("Popularidad (1-100): "))
                nombres.append(nombre)
                artistas.append(artista)
                duraciones.append(duracion)
                popularidades.append(pop)

                print("Canción agregada correctamente.")

        elif opcion == 2:
            print("\n>>> REPORTES <<<")

            if len(nombres) == 0:
                print("No hay canciones registradas.")
            else:
                print(f"Total de canciones: {len(nombres)}")
                print(f"Duración total: {sum(duraciones):.2f} minutos")

                max_pop = max(popularidades)
                min_pop = min(popularidades)

                print(f"Canción más popular: {nombres[popularidades.index(max_pop)]} ({max_pop})")
                print(f"Canción menos popular: {nombres[popularidades.index(min_pop)]} ({min_pop})")

                promedio = sum(popularidades) / len(popularidades)
                print(f"Promedio de popularidad: {promedio:.2f}")
        elif opcion == 3:
            print("\n>>> BUSCAR CANCIONES <<<")
            print("1. Buscar por artista")
            print("2. Buscar por rango de popularidad")

            submenu = int(input("Selecciona (1-2): "))
            if submenu == 1:
                artista_buscar = input("Artista: ").title()
                print("\nResultados:")
                encontrado = False

                for i in range(len(nombres)):
                    if artistas[i] == artista_buscar:
                        print(f"- {nombres[i]} ({popularidades[i]})")
                        encontrado = True

                if not encontrado:
                    print("No hay canciones de ese artista.")
            elif submenu == 2:
                minimo = int(input("Popularidad mínima: "))
                maximo = int(input("Popularidad máxima: "))
                
                print("\nResultados:")
                encontrado = False

                for i in range(len(nombres)):
                    if minimo <= popularidades[i] <= maximo:
                        print(f"- {nombres[i]} - {artistas[i]} ({popularidades[i]})")
                        encontrado = True

                if not encontrado:
                    print("No hay canciones en ese rango.")
        elif opcion == 4:
            print("\n>>> PLAYLIST RECOMENDADA <<<")

            if len(popularidades) == 0:
                print("No hay canciones registradas.")
            else:
                promedio = sum(popularidades) / len(popularidades)
                print(f"Popularidad promedio: {promedio:.2f}\n")

                encontrado = False
                for i in range(len(nombres)):
                    if popularidades[i] > promedio:
                        print(f"- {nombres[i]} - {artistas[i]} ({popularidades[i]})")
                        encontrado = True

                if not encontrado:
                    print("No hay canciones por encima del promedio.")

        elif opcion == 5:
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida.")


main()
