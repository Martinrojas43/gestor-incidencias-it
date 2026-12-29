from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from database import (
    DB_PATH,
    actualizar_estado_incidencia,
    buscar_incidencias_por_usuario,
    filtrar_incidencias_por_estado,
    inicializar_bd,
    insertar_incidencia,
    listar_incidencias,
    obtener_estadisticas_por_estado,
)

ESTADOS_VALIDOS = ("pendiente", "en proceso", "resuelta")
PRIORIDADES_VALIDAS = ("baja", "media", "alta")


@dataclass
class Incidencia:
    id: int
    usuario: str
    titulo: str
    descripcion: str
    categoria: str
    prioridad: str = "media"
    estado: str = "pendiente"
    creada_en: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))


def _filas_a_incidencias(filas: list) -> list[Incidencia]:
    return [
        Incidencia(
            id=fila["id"],
            usuario=fila["usuario"],
            titulo=fila["titulo"],
            descripcion=fila["descripcion"],
            categoria=fila["categoria"],
            prioridad=fila["prioridad"],
            estado=fila["estado"],
            creada_en=fila["creada_en"],
        )
        for fila in filas
    ]


class GestorIncidencias:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path
        inicializar_bd(self.db_path)

    def crear(
        self,
        usuario: str,
        titulo: str,
        descripcion: str,
        categoria: str,
        prioridad: str = "media",
    ) -> Incidencia:
        usuario_limpio = usuario.strip()
        titulo_limpio = titulo.strip()
        descripcion_limpia = descripcion.strip()
        categoria_limpia = categoria.strip()
        prioridad_normalizada = prioridad.strip().lower()
        if prioridad_normalizada not in PRIORIDADES_VALIDAS:
            raise ValueError(f"Prioridad inválida: {prioridad}")

        estado = "pendiente"
        creada_en = datetime.now().strftime("%Y-%m-%d %H:%M")

        nuevo_id = insertar_incidencia(
            usuario=usuario_limpio,
            titulo=titulo_limpio,
            descripcion=descripcion_limpia,
            categoria=categoria_limpia,
            prioridad=prioridad_normalizada,
            estado=estado,
            creada_en=creada_en,
            db_path=self.db_path,
        )
        return Incidencia(
            id=nuevo_id,
            usuario=usuario_limpio,
            titulo=titulo_limpio,
            descripcion=descripcion_limpia,
            categoria=categoria_limpia,
            prioridad=prioridad_normalizada,
            estado=estado,
            creada_en=creada_en,
        )

    def listar(self) -> list[Incidencia]:
        return _filas_a_incidencias(listar_incidencias(self.db_path))

    def buscar_por_id(self, incidencia_id: int) -> Incidencia | None:
        for incidencia in self.listar():
            if incidencia.id == incidencia_id:
                return incidencia
        return None

    def buscar_por_usuario(self, usuario: str) -> list[Incidencia]:
        filas = buscar_incidencias_por_usuario(usuario, self.db_path)
        return _filas_a_incidencias(filas)

    def filtrar_por_estado(self, estado: str) -> list[Incidencia]:
        estado_normalizado = estado.strip().lower()
        if estado_normalizado not in ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido: {estado}")

        filas = filtrar_incidencias_por_estado(estado_normalizado, self.db_path)
        return _filas_a_incidencias(filas)

    def cambiar_estado(self, incidencia_id: int, nuevo_estado: str) -> bool:
        estado_normalizado = nuevo_estado.strip().lower()
        if estado_normalizado not in ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido: {nuevo_estado}")

        return actualizar_estado_incidencia(
            incidencia_id=incidencia_id,
            nuevo_estado=estado_normalizado,
            db_path=self.db_path,
        )

    def obtener_estadisticas(self) -> dict[str, int]:
        conteos = obtener_estadisticas_por_estado(self.db_path)
        estadisticas = {estado: 0 for estado in ESTADOS_VALIDOS}
        for estado, cantidad in conteos.items():
            estadisticas[estado] = cantidad
        estadisticas["total"] = sum(estadisticas.values())
        return estadisticas