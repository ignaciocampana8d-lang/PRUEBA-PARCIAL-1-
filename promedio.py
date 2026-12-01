


def calcular_promedio(numeros):
    """Calcula el promedio (media aritmética) de una lista de números.

    Args:
        numeros (list[int | float]): Lista de valores numéricos.
            Por ejemplo, mediciones de glucosa de un paciente en mg/dL.

    Returns:
        float: El promedio de los valores de la lista.

    Raises:
        ValueError: Si la lista está vacía.
        TypeError: Si algún elemento de la lista no es un número.

    Example:
        >>> calcular_promedio([90, 110, 100])
        100.0
    """
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacía.")

    for valor in numeros:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError(f"Valor no numérico en la lista: {valor!r}")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    # Ejemplo con mediciones de glucosa en ayunas (mg/dL) de un paciente
    glucosa = [92, 105, 98, 110, 101]
    promedio = calcular_promedio(glucosa)
    print(f"Glucosa promedio: {promedio:.1f} mg/dL")
