import unicodedata
import re

# Palabras comunes que no son sintomas — se filtran antes del matching
STOPWORDS = {
    "tengo", "siento", "me", "te", "le", "la", "el", "un", "una",
    "de", "y", "o", "con", "sin", "que", "es", "en", "por", "para",
    "mi", "mis", "muy", "mucho", "mucha", "poco", "algo", "nada",
    "tambien", "ademas", "pero", "aunque", "si", "no", "ya", "mas",
    "hace", "desde", "cuando", "como", "porque", "todo", "toda",
    "dias", "semanas", "meses", "tiempo", "veces", "vez",
}

# Mapa de sinonimos para expandir la busqueda
# El motor busca la clave y la reemplaza por los valores normalizados
SYNONYMS: dict[str, list[str]] = {
    "varices":        ["varices", "venas varicosas", "circulacion"],
    "venas":          ["varices", "circulacion"],
    "piernas":        ["circulacion", "piernas cansadas"],
    "cansancio":      ["cansancio", "fatiga"],
    "fatiga":         ["cansancio", "fatiga cronica"],
    "estres":         ["estres", "ansiedad"],
    "ansioso":        ["ansiedad", "estres"],
    "ansiedad":       ["ansiedad", "estres"],
    "dormir":         ["insomnio"],
    "sueno":          ["insomnio"],
    "insomnio":       ["insomnio"],
    "glucosa":        ["glucosa alta", "diabetes"],
    "azucar":         ["glucosa alta", "diabetes"],
    "diabetes":       ["glucosa alta", "diabetes"],
    "colesterol":     ["colesterol"],
    "inflamacion":    ["inflamacion"],
    "inflamado":      ["inflamacion"],
    "dolor":          ["dolor articular", "inflamacion"],
    "articulaciones": ["dolor articular"],
    "cabello":        ["caida de cabello"],
    "caida":          ["caida de cabello"],
    "pelo":           ["caida de cabello"],
    "piel":           ["piel flacida", "arrugas"],
    "arrugas":        ["arrugas", "piel flacida"],
    "unas":           ["unas quebradizas"],
    "colageno":       ["piel flacida", "arrugas", "dolor articular"],
    "energia":        ["cansancio", "fatiga"],
    "inmune":         ["sistema inmune"],
    "defensas":       ["sistema inmune"],
    "tiroides":       ["hipotiroidismo"],
}

def normalize_text(text: str) -> str:
    """Quita tildes, pasa a lowercase, elimina caracteres especiales."""
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def extract_symptoms(query: str) -> list[str]:
    """
    Extrae sintomas normalizados del texto libre del usuario.
    Expande sinonimos para cubrir mas casos.
    """
    normalized = normalize_text(query)
    words = normalized.split()
    found: set[str] = set()

    # Buscar palabras individuales y pares de palabras en el texto
    for i, word in enumerate(words):
        # Ignorar stopwords
        if word in STOPWORDS:
            continue

        # Palabra simple
        if word in SYNONYMS:
            found.update(SYNONYMS[word])
        else:
            found.add(word)

        # Par de palabras (bigrama) para capturar "piernas cansadas", "glucosa alta", etc.
        if i < len(words) - 1:
            bigram = f"{word} {words[i+1]}"
            if bigram in SYNONYMS:
                found.update(SYNONYMS[bigram])

    return list(found)
