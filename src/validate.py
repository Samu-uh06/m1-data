"""
validate.py — Validaciones y helpers del sistema de gestión.
"""

import re

# ── Campos requeridos para un registro ──────────────────────────────────────
REQUIRED_FIELDS = {"id", "nombre", "email", "edad"}


def validar_no_vacio(valor: str, campo: str) -> str:
    """Retorna el valor limpio o lanza ValueError si está vacío."""
    valor = valor.strip()
    if not valor:
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor


def validar_id(id_str: str) -> str:
    """
    Valida que el ID sea un string alfanumérico no vacío.
    Retorna el ID en mayúsculas para normalizar.
    """
    id_str = validar_no_vacio(id_str, "id")
    if not re.match(r"^[A-Za-z0-9_-]+$", id_str):
        raise ValueError("El ID solo puede contener letras, números, guiones y guiones bajos.")
    return id_str.upper()


def validar_nombre(nombre: str) -> str:
    """Valida que el nombre tenga al menos 2 caracteres y solo letras/espacios."""
    nombre = validar_no_vacio(nombre, "nombre")
    if len(nombre) < 2:
        raise ValueError("El nombre debe tener al menos 2 caracteres.")
    if not re.match(r"^[A-Za-záéíóúÁÉÍÓÚñÑ\s]+$", nombre):
        raise ValueError("El nombre solo puede contener letras y espacios.")
    return nombre.title()


def validar_email(email: str) -> str:
    """Valida formato básico de correo electrónico."""
    email = validar_no_vacio(email, "email")
    patron = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    if not re.match(patron, email):
        raise ValueError(f"El email '{email}' no tiene un formato válido.")
    return email.lower()


def validar_edad(edad_str: str) -> int:
    """Valida que la edad sea un entero entre 1 y 120."""
    edad_str = validar_no_vacio(edad_str, "edad")
    try:
        edad = int(edad_str)
    except ValueError:
        raise ValueError("La edad debe ser un número entero.")
    if not (1 <= edad <= 120):
        raise ValueError("La edad debe estar entre 1 y 120.")
    return edad


def construir_registro(*args, **kwargs) -> dict:
    """
    Construye y valida un diccionario de registro.

    Acepta positional args en orden (id, nombre, email, edad)
    o keyword args con los mismos nombres.

    Ejemplo:
        construir_registro("U01", "Ana Torres", "ana@mail.com", "25")
        construir_registro(id="U01", nombre="Ana Torres", email="ana@mail.com", edad="25")
    """
    # Mapeo posicional → keywords
    campos_orden = ["id", "nombre", "email", "edad"]
    if args:
        if len(args) != len(campos_orden):
            raise ValueError(f"Se esperan {len(campos_orden)} argumentos posicionales: {campos_orden}")
        kwargs = dict(zip(campos_orden, args))

    # Verificar que estén todos los campos
    faltantes = REQUIRED_FIELDS - kwargs.keys()
    if faltantes:
        raise ValueError(f"Faltan campos obligatorios: {faltantes}")

    return {
        "id":     validar_id(str(kwargs["id"])),
        "nombre": validar_nombre(str(kwargs["nombre"])),
        "email":  validar_email(str(kwargs["email"])),
        "edad":   validar_edad(str(kwargs["edad"])),
    }