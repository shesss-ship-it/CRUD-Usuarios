import uuid
import json
import os

archivo = "usuarios.json"

# Cargar usuarios
if os.path.exists(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        try:
            users = json.load(f)
        except json.JSONDecodeError:
            users = []
else:
    users = []

def save_users():
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

menu = """
=========================================
Bienvenidos al sistema gestor de usuarios
=========================================

1. Agregar personas
2. Listar personas en el sistema
3. Buscar una persona
4. Actualizar el nombre de una persona
5. Eliminar un usuario
q. Salir

Selecciona una opcion:
"""

def add_user():
    print("\nDatos del usuario")

    name = input("Dame tu nombre: ")
    phone = input("Dame tu telefono: ")

    user = {
        "id": str(uuid.uuid4())[:8],
        "name": name,
        "telephone": phone
    }

    users.append(user)
    save_users()

    print("\nUsuario agregado correctamente.\n")


def list_users():

    if len(users) == 0:
        print("\nNo existen usuarios registrados.\n")
        return

    print("\nLista de usuarios\n")

    for user in users:
        print("--------------------------")
        print("ID:", user["id"])
        print("Nombre:", user["name"])
        print("Telefono:", user["telephone"])


def search_user():

    name = input("\nNombre a buscar: ")

    for user in users:

        if user["name"].lower() == name.lower():
            print("\nUsuario encontrado")
            print(user)
            return

    print("No existe ese usuario.")


def update_user():

    name = input("\nNombre del usuario a actualizar: ")

    for user in users:

        if user["name"].lower() == name.lower():

            new_name = input("Nuevo nombre: ")

            user["name"] = new_name

            save_users()

            print("Usuario actualizado correctamente.")
            return

    print("No existe ese usuario.")


def delete_user():

    name = input("\nNombre del usuario a eliminar: ")

    for user in users:

        if user["name"].lower() == name.lower():

            users.remove(user)

            save_users()

            print("Usuario eliminado correctamente.")
            return

    print("No existe ese usuario.")


while True:

    option = input(menu)

    if option == "1":
        add_user()

    elif option == "2":
        list_users()

    elif option == "3":
        search_user()

    elif option == "4":
        update_user()

    elif option == "5":
        delete_user()

    elif option.lower() == "q":
        print("\nGracias por utilizar el sistema.")
        break

    else:
        print("\nOpcion no valida.\n")