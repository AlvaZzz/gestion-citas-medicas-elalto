"""Módulo de gestión de citas médicas (versión de prueba)."""

from dataclasses import dataclass
from datetime import date


@dataclass
class Cita:
    paciente: str
    ci: str
    especialidad: str
    fecha: date


class Agenda:
    """Agenda simple de citas en memoria con cupos por especialidad."""

    def __init__(self, cupos_por_dia: int = 20):
        self.cupos_por_dia = cupos_por_dia
        self.citas: list[Cita] = []

    def cupos_disponibles(self, especialidad: str, fecha: date) -> int:
        ocupados = sum(
            1 for c in self.citas
            if c.especialidad == especialidad and c.fecha == fecha
        )
        return self.cupos_por_dia - ocupados

    def registrar(self, paciente: str, ci: str, especialidad: str, fecha: date) -> Cita:
        if self.cupos_disponibles(especialidad, fecha) <= 0:
            raise ValueError(f"No hay cupos para {especialidad} el {fecha}")
        cita = Cita(paciente, ci, especialidad, fecha)
        self.citas.append(cita)
        return cita

    def listar(self, fecha: date) -> list[Cita]:
        return [c for c in self.citas if c.fecha == fecha]
