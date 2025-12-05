import re
from collections import Counter


class ContadorDePalabras:
    def __init__(self, ruta_archivo: str) -> None:
        self.ruta_archivo = ruta_archivo
        self.texto = ""
        self.palabras: list[str] = []

    def leer_archivo(self) -> None:
        """Lee el archivo de texto y guarda su contenido en self.texto."""
        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as f:
                self.texto = f.read()
        except FileNotFoundError:
            print("El archivo no existe")
            raise

    def contar_palabras(self) -> Counter:
        """
        Separa el contenido en palabras, calcula el total
        y devuelve un Counter con la frecuencia de cada palabra.
        """
        if not self.texto:
            print("No hay texto cargado. Llama primero a leer_archivo().")
            return Counter()

        self.palabras = re.findall(r"\w+", self.texto.lower())
        total_palabras = len(self.palabras)
        print(f"Total de palabras: {total_palabras}")

        contador = Counter(self.palabras)
        return contador


if __name__ == "__main__":
    ruta = input("Ingrese la ruta del archivo de texto: ")
    contador_palabras = ContadorDePalabras(ruta)

    try:
        contador_palabras.leer_archivo()
    except FileNotFoundError:
        # Ya se mostró el mensaje en leer_archivo
        exit(1)

    frecuencias = contador_palabras.contar_palabras()

    if frecuencias:
        mas_comunes = frecuencias.most_common(10)
        print("\nLas 10 palabras más frecuentes:")
        for palabra, conteo in mas_comunes:
            print(f"{palabra}: {conteo}")