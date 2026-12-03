import re
import unicodedata

enunciado = r"Calcule a integral \int_0^2 (3x^2 + 1) dx, sabendo que a aceleração é 9,8 m/s^2."

texto = enunciado.lower()

texto = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))

texto = re.sub(r"\d+(?:[.,]\d+)?", " <NUM> ", texto)

tokens = re.findall(r"\\[a-z]+|<num>|[a-z]", texto)

print(tokens)