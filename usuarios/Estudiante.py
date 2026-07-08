from Usuario import Usuario

class Estudiante(Usuario):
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
        discapacidad: bool = False,
        # Compatibilidad con main.py
        id: str | None = None,
        nombre: str | None = None,
        apellido: str | None = None,
        edad: int | None = None,
    ):
        if id is not None and not id_usuario:
            id_usuario = id
        if nombre is not None and not nombres:
            nombres = nombre
        if apellido is not None and not apellidos:
            apellidos = apellido
        super().__init__(id_usuario, cedula, nombres, apellidos, correo, telefono, estado, contraseña)
        self._discapacidad = discapacidad
        self._edad = edad if edad is not None else None


    @property
    def discapacidad(self):
        return self._discapacidad

    @discapacidad.setter
    def discapacidad(self, valor):
        self._discapacidad = valor

    def solicitar_cupo(self):
        pass

    def consultar_horario(self):
        pass

    def mostrar_rol(self):
        return "Estudiante"