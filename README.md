# Gestor de incidencias IT

Aplicación de consola en **Python** con persistencia en **SQLite** que simula el funcionamiento básico de un sistema de Help Desk para registrar, consultar, filtrar y hacer seguimiento de incidencias técnicas.

## Funcionalidades
- Registro de incidencias (`usuario`, `título`, `descripción`, `categoría`, `prioridad`: `baja`, `media`, `alta`).
- Consulta general de incidencias persistidas en SQLite.
- Cambio de estado (`pendiente`, `en proceso`, `resuelta`) con validación.
- Búsqueda de incidencias por usuario (coincidencia parcial, sin distinguir mayúsculas/minúsculas).
- Filtrado por estado.
- Estadísticas básicas (total y conteo por estado).

## Estructura del proyecto
- `main.py`: menú interactivo y entrada/salida por consola.
- `tickets.py`: modelos (`Incidencia`) y lógica de negocio (`GestorIncidencias`).
- `database.py`: acceso a SQLite, creación de tablas y consultas parametrizadas.
- `requirements.txt`: referencia de entorno (sin dependencias externas).

## Ejecución
```bash
py -3.13 main.py