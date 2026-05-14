from app.models.product import Product
from app.schemas.search import UserProfileIn
from app.services.normalizer import normalize_text

# Penalizaciones por nivel de riesgo
PENALTY = {
    "alto":  100,   # elimina el producto (score = 0)
    "medio":  40,
    "bajo":   15,
}

def calculate_score(
    product: Product,
    matched_symptoms: list[str],
    perfil: UserProfileIn | None
) -> tuple[int, list[str]]:
    """
    Calcula el score de compatibilidad de un producto (0-100)
    y genera la lista de alertas personales para el usuario.

    Retorna: (score, alertas)
    """
    alertas: list[str] = []
    score = 0

    # ── PASO 1: Score base por sintomas coincidentes ──────────────────
    for ps in product.producto_sintomas:
        sintoma_norm = normalize_text(ps.sintoma.nombre)
        if any(sintoma_norm in ms or ms in sintoma_norm for ms in matched_symptoms):
            # Relevancia 1-5 multiplicada por 10, max 50 por sintoma
            score += min(ps.relevancia * 10, 50)

    # Limitar score base a 100
    score = min(score, 100)

    # Si no hubo ningun match de sintoma, score minimo de 30 (producto existe)
    if score == 0:
        score = 30

    # ── PASO 2: Penalizaciones por perfil del usuario ─────────────────
    if perfil is None:
        return (score, alertas)

    # Penalizar por embarazo
    if perfil.embarazo:
        for contra in product.contraindicaciones:
            if "embarazo" in normalize_text(contra.condicion):
                penalty = PENALTY[contra.riesgo.value]
                score = max(0, score - penalty)
                nivel = contra.riesgo.value.upper()
                alertas.append(
                    f"⚠️ Riesgo {nivel} en embarazo: {contra.descripcion or contra.condicion}"
                )

    # Penalizar por condiciones del usuario
    for condicion in perfil.condiciones:
        cond_norm = normalize_text(condicion)
        for contra in product.contraindicaciones:
            if cond_norm in normalize_text(contra.condicion):
                penalty = PENALTY[contra.riesgo.value]
                score = max(0, score - penalty)
                nivel = contra.riesgo.value.upper()
                alertas.append(
                    f"⚠️ Precaucion por {condicion} (riesgo {nivel}): "
                    f"{contra.descripcion or contra.condicion}"
                )

    # Penalizar por medicamentos (interacciones)
    for medicamento in perfil.medicamentos:
        med_norm = normalize_text(medicamento)
        for inter in product.interacciones:
            if med_norm in normalize_text(inter.medicamento):
                penalty = PENALTY[inter.riesgo.value]
                score = max(0, score - penalty)
                nivel = inter.riesgo.value.upper()
                alertas.append(
                    f"💊 Interaccion {nivel} con {medicamento}: "
                    f"{inter.descripcion or inter.medicamento}"
                )

    # Penalizar por alergias (busca en ingredientes)
    for alergia in perfil.alergias:
        al_norm = normalize_text(alergia)
        for pi in product.producto_ingredientes:
            if al_norm in normalize_text(pi.ingrediente.nombre):
                score = max(0, score - 50)
                alertas.append(
                    f"🚫 Posible alergia detectada en ingrediente: {pi.ingrediente.nombre}"
                )

    return (max(0, score), alertas)
