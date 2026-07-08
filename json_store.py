import json
import os
from typing import Any


class JsonStore:
    def __init__(self, base_dir: str = "data"):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)

    def _ruta(self, nombre_archivo: str) -> str:
        if not nombre_archivo.endswith(".json"):
            nombre_archivo += ".json"
        return os.path.join(self.base_dir, nombre_archivo)

    def cargar_lista(self, nombre_archivo: str) -> list[dict[str, Any]]:
        ruta = self._ruta(nombre_archivo)
        if not os.path.exists(ruta):
            return []
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
            if isinstance(datos, list):
                return datos
            return []
        except Exception:
            return []

    def guardar_lista(self, nombre_archivo: str, datos: list[dict[str, Any]]) -> None:
        ruta = self._ruta(nombre_archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)

