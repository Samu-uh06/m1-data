"""
service.py — Lógica de negocio: CRUD en memoria.
Los datos se almacenan en una lista de diccionarios.
Un set controla los IDs únicos para evitar duplicados.
"""
 
from validate import construir_registro, validar_id
 
# Almacén en memoria
_registros: list[dict] = []
_ids_usados: set[str] = set()          # set → garantiza unicidad de IDs
 
 
#Helpers internos
 
def _buscar_indice(id_buscado: str) -> int:
    """
    Retorna el índice del registro con ese ID o -1 si no existe.
    Usa list comprehension para obtener las coincidencias.
    """
    coincidencias = [i for i, r in enumerate(_registros) if r["id"] == id_buscado]
    return coincidencias[0] if coincidencias else -1
 
 
#CRUD
def crear_registro(**kwargs) -> dict:
    """
    Crea y almacena un nuevo registro.
    Lanza ValueError si el ID ya existe.
 
    Uso:
        crear_registro(id="U01", nombre="Ana", email="ana@x.com", edad="28")
    """
    registro = construir_registro(**kwargs)
    if registro["id"] in _ids_usados:
        raise ValueError(f"Ya existe un registro con ID '{registro['id']}'.")
    _registros.append(registro)
    _ids_usados.add(registro["id"])
    return registro
 
 
def listar_registros() -> list[dict]:
    """Retorna una copia de todos los registros ordenados por nombre."""
    return sorted(_registros, key=lambda r: r["nombre"])
 
 
def obtener_registro(id_str: str) -> dict | None:
    """Retorna el registro con ese ID o None si no existe."""
    id_str = validar_id(id_str)
    idx = _buscar_indice(id_str)
    return _registros[idx] if idx != -1 else None
 
 
def actualizar_registro(id_str: str, **campos) -> dict:
    """
    Actualiza campos específicos de un registro existente.
    No permite cambiar el ID.
    Lanza KeyError si no existe, ValueError si el campo no es válido.
 
    Uso:
        actualizar_registro("U01", nombre="Ana María", edad="29")
    """
    from validate import validar_nombre, validar_email, validar_edad
 
    id_str = validar_id(id_str)
    idx = _buscar_indice(id_str)
    if idx == -1:
        raise KeyError(f"No se encontró registro con ID '{id_str}'.")
 
    actualizadores = {
        "nombre": validar_nombre,
        "email":  validar_email,
        "edad":   validar_edad,
    }
 
    for campo, valor in campos.items():
        if campo == "id":
            raise ValueError("No se puede modificar el ID de un registro.")
        if campo not in actualizadores:
            raise ValueError(f"Campo desconocido: '{campo}'.")
        _registros[idx][campo] = actualizadores[campo](str(valor))
 
    return _registros[idx]
 
 
def eliminar_registro(id_str: str) -> dict:
    """
    Elimina el registro con ese ID.
    Retorna el registro eliminado o lanza KeyError si no existe.
    """
    id_str = validar_id(id_str)
    idx = _buscar_indice(id_str)
    if idx == -1:
        raise KeyError(f"No se encontró registro con ID '{id_str}'.")
    eliminado = _registros.pop(idx)
    _ids_usados.discard(eliminado["id"])
    return eliminado
 
 
def cargar_desde_lista(datos: list[dict]) -> int:
    """
    Carga masivamente registros desde una lista (p.ej. al leer un archivo).
    Omite los que tengan ID duplicado y retorna cuántos se cargaron.
    """
    cargados = 0
    for item in datos:
        try:
            crear_registro(**item)
            cargados += 1
        except (ValueError, KeyError):
            pass          # ID duplicado u error de validación → se omite
    return cargados
 
 
def exportar_registros() -> list[dict]:
    """Retorna todos los registros tal cual están en memoria (para persistencia)."""
    return list(_registros)
 