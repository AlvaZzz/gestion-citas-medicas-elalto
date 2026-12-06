# Sistema de Gestión de Citas Médicas para un Centro de Salud de El Alto

Proyecto académico de la Maestría en Ingeniería de Software con Inteligencia Artificial (Posgrado UPEA).
Módulo: Fundamentos Avanzados de la Ingeniería de Software.

## Problema

En los centros de salud de primer nivel de El Alto, la asignación de fichas para consulta externa
se realiza de forma manual y presencial. Los pacientes deben formar filas desde la madrugada, no
existe un registro digital de las citas y el personal no cuenta con información oportuna sobre
la demanda por especialidad. Esto afecta a pacientes (en especial adultos mayores, mujeres
embarazadas y niños), al personal de admisión y a los médicos.

## Modelo de proceso

**Modelo Ágil (iterativo-incremental).** El sistema se construye por incrementos funcionales
(registro de pacientes, agenda de citas, reportes), y cada iteración incorpora la
retroalimentación de los usuarios del centro de salud.

## Metodología de desarrollo

**Scrum.** Sprints de dos semanas con Product Backlog priorizado, Sprint Planning,
Daily Scrum, Sprint Review y Sprint Retrospective.

## Estructura del repositorio

```
.
├── README.md
├── .gitignore
└── src/
    ├── citas.py        # Lógica de registro y consulta de citas
    └── main.py         # Programa de prueba
```

## Ejecución

```bash
python src/main.py
```

## Autor

Alvaro Daniel Acarapi Veizaga — GitHub: [@AlvaZzz](https://github.com/AlvaZzz)
