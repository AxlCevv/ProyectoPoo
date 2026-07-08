"""Módulo de compatibilidad.

Varios archivos importan `GestionReportes` desde la raíz del proyecto.
Para evitar errores de importación sin romper la estructura existente,
este módulo actúa como adaptador.
"""

from reportes.GestionReportes import Reporte


class GestionReportes(Reporte):
    def generar(self):
        return ""

