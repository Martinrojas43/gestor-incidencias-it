from tickets import ESTADOS_VALIDOS, GestorIncidencias, Incidencia, PRIORIDADES_VALIDAS


def pedir_texto_no_vacio(etiqueta: str) -> str:
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío. Intentá de nuevo.")


def pedir_prioridad() -> str:
    opciones = ", ".join(PRIORIDADES_VALIDAS)
    while True:
        prioridad = input(f"Prioridad ({opciones}): ").strip().lower()
        if prioridad in PRIORIDADES_VALIDAS:
            return prioridad
        print(f"Prioridad inválida. Elegí entre: {opciones}.")


def mostrar_menu() -> None:
    print("\n=== Gestor de incidencias IT ===")
    print("1. Registrar incidencia")
    print("2. Consultar incidencias")
    print("3. Cambiar estado de incidencia")
    print("4. Buscar incidencias por usuario")
    print("5. Filtrar incidencias por estado")
    print("6. Estadísticas básicas")
    print("0. Salir")


def imprimir_incidencias(titulo_seccion: str, incidencias: list[Incidencia]) -> None:
    print(f"\n--- {titulo_seccion} ---")
    if not incidencias:
        print("No hay incidencias para mostrar.")
        return

    for inc in incidencias:
        print(
            f"#{inc.id} | [{inc.estado.upper()}] [P:{inc.prioridad.upper()}] {inc.titulo} "
            f"| Usuario: {inc.usuario} | Cat: {inc.categoria} | {inc.creada_en}"
        )
        print(f"   Detalle: {inc.descripcion}")


def registrar_incidencia(gestor: GestorIncidencias) -> None:
    print("\n--- Nueva incidencia ---")
    usuario = pedir_texto_no_vacio("Usuario")
    titulo = pedir_texto_no_vacio("Título")
    descripcion = pedir_texto_no_vacio("Descripción")
    categoria = pedir_texto_no_vacio("Categoría (ej. Redes, Hardware, Software)")
    prioridad = pedir_prioridad()

    incidencia = gestor.crear(usuario, titulo, descripcion, categoria, prioridad)
    print(
        f"Incidencia #{incidencia.id} registrada "
        f"| Prioridad: {incidencia.prioridad} | Estado: {incidencia.estado}."
    )


def consultar_incidencias(gestor: GestorIncidencias) -> None:
    imprimir_incidencias("Incidencias registradas", gestor.listar())


def cambiar_estado_incidencia(gestor: GestorIncidencias) -> None:
    print("\n--- Cambiar estado de incidencia ---")
    raw_id = input("ID de la incidencia: ").strip()
    if not raw_id.isdigit():
        print("El ID debe ser un número entero positivo.")
        return

    incidencia_id = int(raw_id)
    print("Estados disponibles: pendiente, en proceso, resuelta")
    nuevo_estado = input("Nuevo estado: ").strip()

    try:
        actualizada = gestor.cambiar_estado(incidencia_id, nuevo_estado)
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    if actualizada:
        print(f"Incidencia #{incidencia_id} actualizada a '{nuevo_estado.lower()}'.")
    else:
        print(f"No se encontró ninguna incidencia con ID #{incidencia_id}.")


def buscar_por_usuario_menu(gestor: GestorIncidencias) -> None:
    usuario = pedir_texto_no_vacio("Usuario a buscar")
    resultados = gestor.buscar_por_usuario(usuario)
    imprimir_incidencias(f"Resultados para '{usuario}'", resultados)


def filtrar_por_estado_menu(gestor: GestorIncidencias) -> None:
    opciones = ", ".join(ESTADOS_VALIDOS)
    estado = pedir_texto_no_vacio(f"Estado ({opciones})")
    try:
        resultados = gestor.filtrar_por_estado(estado)
    except ValueError as exc:
        print(f"Error: {exc}")
        return
    imprimir_incidencias(f"Incidencias en estado '{estado.lower()}'", resultados)


def mostrar_estadisticas(gestor: GestorIncidencias) -> None:
    stats = gestor.obtener_estadisticas()
    print("\n--- Estadísticas de incidencias ---")
    print(f"Total:       {stats['total']}")
    print(f"Pendientes:  {stats['pendiente']}")
    print(f"En proceso:  {stats['en proceso']}")
    print(f"Resueltas:   {stats['resuelta']}")


def main() -> None:
    gestor = GestorIncidencias()
    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            registrar_incidencia(gestor)
        elif opcion == "2":
            consultar_incidencias(gestor)
        elif opcion == "3":
            cambiar_estado_incidencia(gestor)
        elif opcion == "4":
            buscar_por_usuario_menu(gestor)
        elif opcion == "5":
            filtrar_por_estado_menu(gestor)
        elif opcion == "6":
            mostrar_estadisticas(gestor)
        elif opcion == "0":
            print("Saliendo del gestor...")
            break
        else:
            print("Opción inválida. Elegí 1, 2, 3, 4, 5, 6 o 0.")


if __name__ == "__main__":
    main()