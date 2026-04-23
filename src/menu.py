"""
menu.py — Interfaz de consola: menú interactivo.
"""

import service
import file
import integration


def _sep(titulo: str = "") -> None:
    linea = "─" * 50
    print(f"\n{linea}")
    if titulo:
        print(f"  {titulo}")
        print(linea)


def _input(prompt: str) -> str:
    return input(f"  {prompt}: ").strip()


def _pausar() -> None:
    input("\n  [Enter para continuar]")


# ── Opciones del menú ────────────────────────────────────────────────────────

def _crear() -> None:
    _sep("Crear registro")
    try:
        id_     = _input("ID")
        nombre  = _input("Nombre")
        email   = _input("Email")
        edad    = _input("Edad")
        r = service.crear_registro(id=id_, nombre=nombre, email=email, edad=edad)
        file.guardar_registros(service.exportar_registros())
        print(f"\n  ✔ Creado: {r['id']} — {r['nombre']}")
    except (ValueError, OSError) as e:
        print(f"\n  ✘ {e}")
    _pausar()


def _listar() -> None:
    _sep("Listado de registros")
    registros = service.listar_registros()
    if not registros:
        print("  Sin registros.")
    for r in registros:
        print(f"  {r['id']:10} {r['nombre']:20} {r['email']:25} {r['edad']} años")
    _pausar()


def _actualizar() -> None:
    _sep("Actualizar registro")
    try:
        id_ = _input("ID del registro a actualizar")
        print("  (Deja en blanco los campos que no quieras cambiar)")
        nombre = _input("Nuevo nombre")
        email  = _input("Nuevo email")
        edad   = _input("Nueva edad")

        cambios = {}
        if nombre: cambios["nombre"] = nombre
        if email:  cambios["email"]  = email
        if edad:   cambios["edad"]   = edad

        if not cambios:
            print("  Sin cambios.")
        else:
            r = service.actualizar_registro(id_, **cambios)
            file.guardar_registros(service.exportar_registros())
            print(f"\n  ✔ Actualizado: {r['id']} — {r['nombre']}")
    except (ValueError, KeyError, OSError) as e:
        print(f"\n  ✘ {e}")
    _pausar()


def _eliminar() -> None:
    _sep("Eliminar registro")
    try:
        id_ = _input("ID del registro a eliminar")
        r = service.eliminar_registro(id_)
        file.guardar_registros(service.exportar_registros())
        print(f"\n  ✔ Eliminado: {r['id']} — {r['nombre']}")
    except (KeyError, ValueError, OSError) as e:
        print(f"\n  ✘ {e}")
    _pausar()


def _reporte() -> None:
    _sep("Reporte pandas")
    integration.mostrar_tabla()
    integration.mostrar_resumen()
    _pausar()


def _buscar() -> None:
    _sep("Buscar por campo")
    campo = _input("Campo (id / nombre / email / edad)")
    valor = _input("Valor a buscar")
    resultado = integration.buscar_por_campo(campo, valor)
    if resultado.empty:
        print("  Sin coincidencias.")
    else:
        print(resultado.to_string(index=False))
    _pausar()


# ── Bucle principal ──────────────────────────────────────────────────────────

OPCIONES = {
    "1": ("Crear registro",     _crear),
    "2": ("Listar registros",   _listar),
    "3": ("Actualizar registro",_actualizar),
    "4": ("Eliminar registro",  _eliminar),
    "5": ("Reporte / stats",    _reporte),
    "6": ("Buscar por campo",   _buscar),
    "0": ("Salir",              None),
}


def iniciar() -> None:
    """Carga datos del archivo y lanza el menú."""
    datos = file.leer_registros()
    cargados = service.cargar_desde_lista(datos)
    if cargados:
        print(f"  ✔ {cargados} registro(s) cargado(s) desde archivo.")

    while True:
        _sep("Sistema de Gestión")
        for clave, (etiqueta, _) in OPCIONES.items():
            print(f"  {clave}. {etiqueta}")
        opcion = _input("Opción")

        if opcion == "0":
            print("\n  Hasta luego.\n")
            break
        elif opcion in OPCIONES:
            OPCIONES[opcion][1]()
        else:
            print("  Opción no válida.")