# cliente.py
import os
import re

class Cliente:
    def __init__(self, cliente_id):
        self.cliente_id = cliente_id
        self.archivo = f"data/cliente_{self.cliente_id}.txt"

    def existe(self):
        return os.path.exists(self.archivo)

    def obtener_datos(self):
        if not self.existe():
            return None

        with open(self.archivo, "r", encoding="utf-8") as f:
            datos = {}
            comentarios = []
            for linea in f:
                if linea.startswith("- "):
                    comentarios.append(linea.strip())
                elif ":" in linea:
                    k, v = linea.strip().split(":", 1)
                    datos[k.strip()] = v.strip()
            datos["Comentarios"] = comentarios
            return datos

    def agregar_comentario(self, comentario):
        if not self.existe() or not comentario.strip():
            return False
        with open(self.archivo, "a", encoding="utf-8") as f:
            f.write(f"- {comentario.strip()}\n")
        return True


class ClienteManager:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)

    def _siguiente_id(self):
        archivos = [f for f in os.listdir(self.data_dir) if f.startswith("cliente_") and f.endswith(".txt")]
        if not archivos:
            return 1
        ids = [int(f.split("_")[1].split(".")[0]) for f in archivos]
        return max(ids) + 1

    def _es_correo_valido(self, correo):
        return re.match(r"[^@]+@[^@]+\.[^@]+", correo)

    def crear_cliente(self, nombre, correo, telefono, solicitud):
        if not nombre or not self._es_correo_valido(correo) or not telefono.isdigit() or not solicitud:
            return None

        cliente_id = self._siguiente_id()
        archivo = os.path.join(self.data_dir, f"cliente_{cliente_id}.txt")

        with open(archivo, "w", encoding="utf-8") as f:
            f.write(f"ID: {cliente_id}\n")
            f.write(f"Nombre: {nombre}\n")
            f.write(f"Correo: {correo}\n")
            f.write(f"Teléfono: {telefono}\n")
            f.write(f"Solicitud: {solicitud}\n")
            f.write("Comentarios:\n")

        return cliente_id

    def obtener_cliente(self, cliente_id):
        return Cliente(cliente_id)
