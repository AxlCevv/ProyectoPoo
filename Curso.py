class CursoNivelacion:
    def __init__(self, id_curso: str | None = None, nombre: str = "", nivel: str = "", cupo_maximo: int = 0,
                 periodo=None, carrera=None):
        # Se soportan dos estilos de construcción:
        # 1) CursoNivelacion(id_curso, nombre, nivel, cupo_maximo)
        # 2) CursoNivelacion(nombre, periodo, carrera) -> usado en main.py actual.
        self._id_curso = id_curso
        self._nombre = nombre
        self._nivel = nivel
        self._cupo_maximo = int(cupo_maximo) if cupo_maximo else 0
        self._periodo = periodo
        self._carrera = carrera

    @property
    def id_curso(self):
        return self._id_curso

    @property
    def nombre(self):
        return self._nombre

    @property
    def nivel(self):
        return self._nivel

    @property
    def cupo_maximo(self):
        return self._cupo_maximo

    @property
    def periodo(self):
        return self._periodo

    @property
    def carrera(self):
        return self._carrera

    def asignar_docente(self, docente=None):
        # En esta versión, la asignación del docente se gestiona vía CargaAcademica.
        return docente


