from Usuario import Usuario


class Docente(Usuario):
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
        titulo: str = "",
        especialidad: str = "",
        # Compatibilidad con main.py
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
        self._titulo = titulo
        self._especialidad = especialidad


    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        self._titulo = valor

    @property
    def especialidad(self):
        return self._especialidad

    @especialidad.setter
    def especialidad(self, valor):
        self._especialidad = valor

    def registrar_notas(self):
        pass

    def registrar_asistencia(self):
        pass

    def mostrar_rol(self):
        return "Docente"