import uuid

# Lista donde se almacenaran los usuarios
usuarios = []


# ===========================
# Funcion para agregar usuario
# ===========================
def agregar_usuario(*args, **kwargs):
    nombre = input("Nombre: ")
    telefono = input("Telefono: ")

    usuario = {
        "id": str(uuid.uuid4())[:8],
        "nombre": nombre,
        "telefono": telefono
    }

    usuarios.append(usuario)

    print("\nUsuario agregado correctamente.\n")


# ===========================
# Mostrar todos los usuarios
# ===========================
def listar_usuarios():

    if not usuarios:
        print("\nNo hay usuarios registrados.\n")
        return

    print("\n===== LISTA DE USUARIOS =====")

    for usuario in usuarios:
        print("---------------------------")
        print("ID:", usuario["id"])
        print("Nombre:", usuario["nombre"])
        print("Telefono:", usuario["telefono"])


# ===========================
# Buscar usuario
# ===========================
def buscar_usuario(*args):

    nombre = input("Nombre a buscar: ")

    encontrado = False

    for usuario in usuarios:

        if usuario["nombre"].lower() == nombre.lower():

            print("\nUsuario encontrado")
            print(usuario)

            encontrado = True

    if not encontrado:
        print("Ese usuario no existe.")


# ===========================
# Actualizar usuario
# ===========================
def actualizar_usuario(**kwargs):

    nombre = input("Nombre del usuario: ")

    for usuario in usuarios:

        if usuario["nombre"].lower() == nombre.lower():

            nuevo = input("Nuevo nombre: ")

            usuario["nombre"] = nuevo

            print("Usuario actualizado correctamente.")

            return

    print("Usuario no encontrado.")


# ===========================
# Eliminar usuario
# ===========================
def eliminar_usuario():

    nombre = input("Nombre del usuario a eliminar: ")

    for usuario in usuarios:

        if usuario["nombre"].lower() == nombre.lower():

            usuarios.remove(usuario)

            print("Usuario eliminado correctamente.")

            return

    print("Usuario no encontrado.")


# ===========================
# Menu principal
# ===========================

while True:

    print("""
====================================
Sistema Gestor de Usuarios
====================================

1. Agregar personas
2. Listar personas
3. Buscar una persona
4. Actualizar nombre
5. Eliminar usuario
q. Salir
""")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        agregar_usuario()

    elif opcion == "2":
        listar_usuarios()

    elif opcion == "3":
        buscar_usuario()

    elif opcion == "4":
        actualizar_usuario()

    elif opcion == "5":
        eliminar_usuario()

    elif opcion.lower() == "q":
        print("Gracias por utilizar el sistema.")
        break

    else:
        print("Opcion no valida.")