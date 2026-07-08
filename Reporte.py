from abc import ABC, abstractmethod


class Reporte(ABC):
    """Contrato mínimo para reportes."""

    @abstractmethod
    def generar(self):
        raise NotImplementedError

