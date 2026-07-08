from Usuario import Usuario
from reportes.GestionReportes import Reporte


class GestionReportes(Reporte):
    """Adaptador mínimo para mantener compatibilidad con el proyecto existente."""

    def generar(self):
        return "" 



class Administrador(Usuario, GestionReportes):
    def __init__(
        self,
        id_usuario: str = "",
        cedula: str = "",
        nombres: str = "",
        apellidos: str = "",
        correo: str = "",
        telefono: str = "",
        estado: str = "Activo",
        contraseña: str = "",
        cargo: str = "Administrador",
        # Compatibilidad: el main usa parámetros abreviados.
        id: str | None = None,
        nombre: str | None = None,
        apellido: str | None = None,
    ):
        if id is not None and not id_usuario:
            id_usuario = id
        if nombre is not None and not nombres:
            nombres = nombre
        if apellido is not None and not apellidos:
            apellidos = apellido

        super().__init__(id_usuario, cedula, nombres, apellidos, correo, telefono, estado, contraseña)

        self._cargo = cargo


    @property
    def cargo(self):
        return self._cargo

    @cargo.setter
    def cargo(self, valor):
        self._cargo = valor

    def gestionar_usuarios(self):
        pass

    def configurar_parametros(self):
        pass

    def mostrar_rol(self):
        return "Administrador"
    