import os
import re

class Cliente:
    def __init__(self, cliente_id):
        self.cliente_id = cliente_id
        self.archivo = f"cliente_{self.cliente_id}.txt"

    def existe(self):
        return os.path.exists(self.archivo)

    def ver_perfil(self):
        if not self.existe():
            print("❌ Cliente no encontrado.")
            return
        with open(self.archivo, "r", encoding="utf-8") as f:
            print("\n📄 Datos del cliente:")
            print(f.read())

    def agregar_comentario(self, comentario):
        if not self.existe():
            print("❌ Cliente no encontrado.")
            return
        if not comentario.strip():
            print("❌ El comentario no puede estar vacío.")
            return
        with open(self.archivo, "a", encoding="utf-8") as f:
            f.write(f"- {comentario.strip()}\n")
        print("💬 Comentario guardado.")


class ClienteManager:
    def __init__(self):
        self.directorio = os.getcwd()

    def _siguiente_id(self):
        archivos = [f for f in os.listdir(self.directorio) if f.startswith("cliente_") and f.endswith(".txt")]
        if not archivos:
            return 1
        ids = [int(f.split("_")[1].split(".")[0]) for f in archivos]
        return max(ids) + 1

    def _es_correo_valido(self, correo):
        return re.match(r"[^@]+@[^@]+\.[^@]+", correo)

    def crear_cliente(self):
        print("\n--- Crear nuevo cliente ---")

        nombre = input("Nombre completo: ").strip()
        if not nombre:
            print("❌ El nombre no puede estar vacío.")
            return

        correo = input("Correo: ").strip()
        if not correo or not self._es_correo_valido(correo):
            print("❌ Correo inválido.")
            return

        telefono = input("Teléfono: ").strip()
        if not telefono.isdigit():
            print("❌ El teléfono debe contener solo números.")
            return

        solicitud = input("¿Qué solicita?: ").strip()
        if not solicitud:
            print("❌ La solicitud no puede estar vacía.")
            return

        cliente_id = self._siguiente_id()
        archivo = f"cliente_{cliente_id}.txt"

        with open(archivo, "w", encoding="utf-8") as f:
            f.write(f"ID: {cliente_id}\n")
            f.write(f"Nombre: {nombre}\n")
            f.write(f"Correo: {correo}\n")
            f.write(f"Teléfono: {telefono}\n")
            f.write(f"Solicitud: {solicitud}\n")
            f.write("Comentarios:\n")

        print(f"✅ Cliente creado con ID {cliente_id}. Archivo: {archivo}")

    def cliente_existe(self, cliente_id):
        return os.path.exists(f"cliente_{cliente_id}.txt")

    def obtener_cliente(self, cliente_id):
        return Cliente(cliente_id)


class CRM:
    def __init__(self):
        self.manager = ClienteManager()

    def mostrar_menu(self):
        while True:
            print("\n===== MINI CRM CON CLASES =====")
            print("1. Crear nuevo cliente (empresa)")
            print("2. Ver perfil del cliente")
            print("3. Cliente: escribir comentario")
            print("4. Salir")

            opcion = input("Elige una opción: ").strip()

            if opcion == "1":
                self.manager.crear_cliente()
            elif opcion == "2":
                self.ver_cliente()
            elif opcion == "3":
                self.comentario_cliente()
            elif opcion == "4":
                print("👋 Saliendo...")
                break
            else:
                print("❌ Opción inválida.")

    def ver_cliente(self):
        cliente_id = input("ID de cliente: ").strip()
        if not cliente_id.isdigit():
            print("❌ El ID debe ser numérico.")
            return
        cliente = self.manager.obtener_cliente(cliente_id)
        cliente.ver_perfil()

    def comentario_cliente(self):
        cliente_id = input("ID de cliente: ").strip()
        if not cliente_id.isdigit():
            print("❌ El ID debe ser numérico.")
            return
        comentario = input("Escribe tu comentario: ")
        cliente = self.manager.obtener_cliente(cliente_id)
        cliente.agregar_comentario(comentario)


# Ejecutar el programa
if __name__ == "__main__":
    crm = CRM()
    crm.mostrar_menu()
