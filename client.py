import requests

BASE_URL = "http://127.0.0.1:5000"


def registro():
    usuario = input("Usuario: ")
    password = input("Contraseña: ")

    response = requests.post(f"{BASE_URL}/registro", json={
        "usuario": usuario,
        "contraseña": password
    })

    print(response.json())


def login():
    usuario = input("Usuario: ")
    password = input("Contraseña: ")

    response = requests.post(f"{BASE_URL}/login", json={
        "usuario": usuario,
        "contraseña": password
    })

    print(response.json())


def ver_tareas():
    response = requests.get(f"{BASE_URL}/tareas")
    if response.status_code == 200:
        print("Solicitud completada correctamente. Ingresá al siguiente link para visualizar el contenido: http://127.0.0.1:5000/tareas")


def menu():
    while True:
        print("\n***** Menú *****")
        print("1. Registrarse")
        print("2. Ingresar")
        print("3. Ver tareas")
        print("4. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            registro()
        elif opcion == "2":
            login()
        elif opcion == "3":
            ver_tareas()
        elif opcion == "4":
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()