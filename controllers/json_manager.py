import json
import os

class JsonManager:
    @staticmethod
    def leer_datos(ruta_archivo):
        if not os.path.exists(ruta_archivo):
            return []
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            try:
                return json.load(archivo)
            except json.JSONDecodeError:
                return []

    @staticmethod
    def guardar_datos(ruta_archivo, datos):
        os.makedirs(os.path.dirname(ruta_archivo), exist_ok=True)
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)