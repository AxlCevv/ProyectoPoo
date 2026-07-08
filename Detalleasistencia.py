from Asistencia import Asistencia


class DetalleAsistencia:
    """Detalle de asistencia de un estudiante (estado: Presente/Ausente)."""

    def __init__(self, estudiante, asistencia: Asistencia, estado: str, observacion: str = ""):
        self.estudiante = estudiante
        self.asistencia = asistencia
        self.estado = estado  # "Presente" | "Ausente"
        self.observacion = observacion

    @property
    def presente(self) -> bool:
        return str(self.estado).strip().lower() == "presente"

