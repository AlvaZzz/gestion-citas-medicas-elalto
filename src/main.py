"""Programa de prueba del módulo de citas."""

from datetime import date

from citas import Agenda


def main() -> None:
    agenda = Agenda(cupos_por_dia=3)
    hoy = date.today()

    agenda.registrar("Juana Mamani", "4567890", "Medicina General", hoy)
    agenda.registrar("Pedro Quispe", "5678901", "Pediatría", hoy)

    print(f"Citas registradas para {hoy}:")
    for i, cita in enumerate(agenda.listar(hoy), start=1):
        print(f"  {i}. {cita.paciente} (CI {cita.ci}) - {cita.especialidad}")

    libres = agenda.cupos_disponibles("Medicina General", hoy)
    print(f"Cupos disponibles en Medicina General: {libres}")


if __name__ == "__main__":
    main()
