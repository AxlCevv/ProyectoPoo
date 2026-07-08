from __future__ import annotations

from dataclasses import asdict
from typing import Any

from json_store import JsonStore


class RepoBase:
    def __init__(self, store: JsonStore, archivo: str):
        self._store = store
        self._archivo = archivo

    def listar(self) -> list[dict[str, Any]]:
        return self._store.cargar_lista(self._archivo)

    def guardar(self, items: list[dict[str, Any]]) -> None:
        self._store.guardar_lista(self._archivo, items)


class RepoUsuarios(RepoBase):
    def __init__(self, store: JsonStore):
        super().__init__(store, "usuarios")

    def agregar(self, usuario_dict: dict[str, Any]) -> None:
        items = self.listar()
        items.append(usuario_dict)
        self.guardar(items)

    def encontrar_por_username(self, username: str) -> dict[str, Any] | None:
        for u in self.listar():
            if u.get("username") == username:
                return u
        return None


class RepoEstudiantes(RepoBase):
    def __init__(self, store: JsonStore):
        super().__init__(store, "estudiantes")

    def agregar(self, estudiante_dict: dict[str, Any]) -> None:
        items = self.listar()
        items.append(estudiante_dict)
        self.guardar(items)


class RepoMatriculas(RepoBase):
    def __init__(self, store: JsonStore):
        super().__init__(store, "matriculas")

    def agregar(self, matricula_dict: dict[str, Any]) -> None:
        items = self.listar()
        items.append(matricula_dict)
        self.guardar(items)


class RepoAsistencias(RepoBase):
    def __init__(self, store: JsonStore):
        super().__init__(store, "asistencias")

    def agregar(self, asistencia_dict: dict[str, Any]) -> None:
        items = self.listar()
        items.append(asistencia_dict)
        self.guardar(items)


class RepoEvaluaciones(RepoBase):
    def __init__(self, store: JsonStore):
        super().__init__(store, "evaluaciones")

    def agregar(self, evaluacion_dict: dict[str, Any]) -> None:
        items = self.listar()
        items.append(evaluacion_dict)
        self.guardar(items)

