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
```

## Contexto académico y perfil
Proyecto personal desarrollado para afianzar programación modular, modelado de datos y procesos de soporte IT (orientado a roles Trainee / Jr. en Help Desk, Soporte Técnico, QA o Análisis Funcional).

## Preguntas frecuentes y decisiones de diseño (FAQ)

### ¿Por qué usaste SQLite y no dejaste los datos en memoria?
Para que las incidencias no se pierdan al cerrar el programa. SQLite permite trabajar con SQL real (tablas, filtros, `GROUP BY`) en un solo archivo local (`incidencias.db`), sin necesidad de instalar ni levantar un servidor de base de datos aparte.

### ¿Por qué dividiste el código en `main.py`, `tickets.py` y `database.py`?
Para separar responsabilidades y hacer el código más fácil de mantener y leer:
- `main.py` se encarga solo de la interacción por consola (menú y entrada/salida).
- `tickets.py` concentra el modelo (`Incidencia`) y las reglas de negocio (validaciones de estado y prioridad).
- `database.py` aísla todas las consultas SQL, de modo que si mañana se cambia el motor de base de datos, no hay que tocar la lógica ni el menú.

### ¿Por qué se usan consultas parametrizadas (`?`) en SQLite?
Para evitar inyección SQL y prevenir errores cuando el texto de una incidencia incluye comillas u otros caracteres especiales.

### ¿Por qué `incidencias.db` no está subido al repositorio?
Porque es un archivo de datos local generado en tiempo de ejecución. Se excluye en `.gitignore` para mantener el repositorio limpio y evitar subir datos de prueba; al ejecutar `py -3.13 main.py`, la base se crea automáticamente.

### ¿Qué representa el uso de `@dataclass` en `Incidencia`?
Reduce código repetitivo (como escribir `__init__` manualmente) y deja bien claro qué atributos componen una incidencia, sus tipos y valores por defecto (`prioridad="media"`, `estado="pendiente"`).

### ¿Cómo maneja la búsqueda por usuario?
Usa `LIKE` con comodines (`%texto%`) y `COLLATE NOCASE` en SQLite para permitir coincidencias parciales sin importar si el usuario se escribe en mayúsculas o minúsculas.

### ¿Cómo se calculan las estadísticas?
Se resuelven directamente en SQLite con `SELECT estado, COUNT(*) FROM incidencias GROUP BY estado` en lugar de traer todos los registros a Python para contarlos, lo cual es más eficiente.

### ¿Qué mejoras futuras se podrían sumar?
- Exportar reportes de incidencias a CSV.
- Agregar tests automatizados (por ejemplo con `pytest`) usando una base de datos temporal.
- Sumar una interfaz web (por ejemplo con Flask o FastAPI) reutilizando `tickets.py` y `database.py`.
