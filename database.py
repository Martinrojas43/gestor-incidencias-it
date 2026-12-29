import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "incidencias.db"


def obtener_conexion(db_path: Path = DB_PATH) -> sqlite3.Connection:
    conexion = sqlite3.connect(db_path)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_bd(db_path: Path = DB_PATH) -> None:
    with obtener_conexion(db_path) as conexion:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS incidencias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL,
                titulo TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                categoria TEXT NOT NULL,
                prioridad TEXT NOT NULL DEFAULT 'media',
                estado TEXT NOT NULL DEFAULT 'pendiente',
                creada_en TEXT NOT NULL
            )
            """
        )
        conexion.commit()


def insertar_incidencia(
    usuario: str,
    titulo: str,
    descripcion: str,
    categoria: str,
    prioridad: str,
    estado: str,
    creada_en: str,
    db_path: Path = DB_PATH,
) -> int:
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            INSERT INTO incidencias (
                usuario, titulo, descripcion, categoria, prioridad, estado, creada_en
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (usuario, titulo, descripcion, categoria, prioridad, estado, creada_en),
        )
        conexion.commit()
        return int(cursor.lastrowid)


def listar_incidencias(db_path: Path = DB_PATH) -> list[sqlite3.Row]:
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            SELECT id, usuario, titulo, descripcion, categoria, prioridad, estado, creada_en
            FROM incidencias
            ORDER BY id DESC
            """
        )
        return cursor.fetchall()


def buscar_incidencias_por_usuario(
    usuario: str,
    db_path: Path = DB_PATH,
) -> list[sqlite3.Row]:
    patron = f"%{usuario.strip()}%"
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            SELECT id, usuario, titulo, descripcion, categoria, prioridad, estado, creada_en
            FROM incidencias
            WHERE usuario LIKE ? COLLATE NOCASE
            ORDER BY id DESC
            """,
            (patron,),
        )
        return cursor.fetchall()


def filtrar_incidencias_por_estado(
    estado: str,
    db_path: Path = DB_PATH,
) -> list[sqlite3.Row]:
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            SELECT id, usuario, titulo, descripcion, categoria, prioridad, estado, creada_en
            FROM incidencias
            WHERE estado = ?
            ORDER BY id DESC
            """,
            (estado,),
        )
        return cursor.fetchall()


def actualizar_estado_incidencia(
    incidencia_id: int,
    nuevo_estado: str,
    db_path: Path = DB_PATH,
) -> bool:
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            UPDATE incidencias
            SET estado = ?
            WHERE id = ?
            """,
            (nuevo_estado, incidencia_id),
        )
        conexion.commit()
        return cursor.rowcount > 0


def obtener_estadisticas_por_estado(db_path: Path = DB_PATH) -> dict[str, int]:
    with obtener_conexion(db_path) as conexion:
        cursor = conexion.execute(
            """
            SELECT estado, COUNT(*) AS cantidad
            FROM incidencias
            GROUP BY estado
            """
        )
        return {fila["estado"]: int(fila["cantidad"]) for fila in cursor.fetchall()}