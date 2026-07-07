#ejercicio 2 (adopcion de mascotas)
lista_mascotas = []
def agregar_mascotas(mascotas):
    mascota={

    }
    nombre= input("Ingrese el nombre del animal: ").strip()
    if nombre != '':
        mascota["nombre"]=nombre
    else:
        print("No se ha podido ingresar el registro, debe escribir un nombre")
        return None
    edad=int(input("Ingrese la edad de la mascota en años: "))
    if edad >= 0:
        mascota["edad"]=edad
    else:
        print("No se ha podido guardar el registro, debe ingresar numeros positivos")
        return None
    peso=float(input("Ingrese el peso de la mascota en kilogramos: "))
    if peso > 0:
        mascota["peso"]=peso
    else:
        print("No se ha podido guardar el registro, debe ingresar numeros positivos")
        return None
        
    mascota["listo_adopcion"]=False
    mascotas.append(mascota)
def mostrar_menu():
    print("==== MENÚ PRINCIPAL ====")
    print("1.-Agregar mascota\n2.-Buscar mascota\n3.-Registrar adopcion (Eliminar)\n4.-Actualizar estado de adopcion\n5.-Mostrar mascotas del refugio\n6.-Salir")

def leer_opcion():
    try:
        opcion_elegida=int(input("Escoja una opcion (1-6): "))
        if opcion_elegida <= 0 or opcion_elegida > 6:
            print("Opcion no valida")
        else:
            return opcion_elegida
    except ValueError:
        print("Debe ingresar un numero")

def buscador_mascotas(nombre,mascotas):
    for i,animal in enumerate(mascotas):
        if nombre == animal["nombre"]:
            return i
    return -1

def listo_adopcion(lista):
    for animal in lista:
        if animal["edad"] <= 5:
            animal["listo_adopcion"]=True

def mostrar_actualizado(lista):
    listo_adopcion(lista)
    print("=== LISTA DE MASCOTAS ===")
    for animal in lista:
        print(f"Nombre: {animal["nombre"]}\nEdad: {animal["edad"]} años\nPeso: {animal["peso"]} kg")
        if animal["listo_adopcion"]==True:
            print("Estado: LISTO PARA ADOPCION")
        else:
            print("Estado: EN EVALUACION SENIOR")
        print("*" *30)
while True:
    try:
        mostrar_menu()
        match leer_opcion():
            case 1:
                agregar_mascotas(lista_mascotas)
            case 2:
                nombre_a_buscar =input("Ingrese el nombre a buscar: ")
                buscador_mascotas(nombre_a_buscar,lista_mascotas)
                indice =buscador_mascotas(nombre_a_buscar,lista_mascotas)
                if indice != -1:
                    print(f"nombre: {lista_mascotas[indice]["nombre"]} edad: {lista_mascotas[indice]["edad"]} peso: {lista_mascotas[indice]["peso"]}")
                else:
                    print("Mascota no encontrada")        
            case 3:
                nombre_a_eliminar=input("Ingrese el nombre a eliminar: ")
                indice= buscador_mascotas(nombre_a_eliminar,lista_mascotas)
                if indice !=-1:
                    lista_mascotas.pop(indice)
                else:
                    print(f"La mascota {nombre_a_eliminar} no se encuentra en el refugio")
            case 4:
                listo_adopcion(lista_mascotas)
            case 5:
                mostrar_actualizado(lista_mascotas)
            case 6:
                print("Gracias por usar el sistema del refugio. ¡Adopta, no compres!")
                break
            case _:
                print("Opcion no valida")
    except ValueError:
        print("Escoja una opcion numerica")