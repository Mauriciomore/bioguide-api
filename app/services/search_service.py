from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.product import Product
from app.models.symptom import Symptom, ProductSymptom
from app.schemas.search import SearchRequest, SearchResult, SearchResultItem
from app.schemas.product import ProductDetail, IngredientOut, ContraOut, InteractionOut
from app.services.normalizer import extract_symptoms, normalize_text
from app.services.scoring_service import calculate_score

def _product_to_detail(product: Product) -> ProductDetail:
    """Convierte el modelo ORM Product al schema de detalle para la API."""
    ingredientes = [
        IngredientOut(
            nombre=pi.ingrediente.nombre,
            beneficios=pi.ingrediente.beneficios
        )
        for pi in product.producto_ingredientes
    ]
    contras = [
        ContraOut(
            condicion=c.condicion,
            riesgo=c.riesgo.value,
            descripcion=c.descripcion
        )
        for c in product.contraindicaciones
    ]
    interacciones = [
        InteractionOut(
            medicamento=i.medicamento,
            riesgo=i.riesgo.value,
            descripcion=i.descripcion
        )
        for i in product.interacciones
    ]
    sintomas = [ps.sintoma.nombre for ps in product.producto_sintomas]
    imagenes = [img.url for img in sorted(product.imagenes, key=lambda x: x.orden)]

    return ProductDetail(
        id=product.id,
        nombre=product.nombre,
        descripcion=product.descripcion,
        descripcion_larga=product.descripcion_larga,
        precio=float(product.precio),
        sku=product.sku,
        marca=product.marca,
        imagen_principal=product.imagen_principal,
        disponible=product.disponible,
        stock=product.stock,
        modo_uso=product.modo_uso,
        advertencias=product.advertencias,
        categoria_id=product.categoria_id,
        ingredientes=ingredientes,
        sintomas=sintomas,
        beneficios=[],      # campo para futuro: lista de beneficios en texto
        contraindicaciones=contras,
        interacciones=interacciones,
        imagenes=imagenes,
    )


def search_by_symptoms(db: Session, request: SearchRequest) -> SearchResult:
    """
    Motor principal de busqueda por sintomas.
    1. Normaliza el texto del usuario
    2. Identifica sintomas
    3. Busca productos relacionados
    4. Calcula score segun perfil
    5. Ordena y devuelve resultados
    """
    # PASO 1 — Extraer y normalizar sintomas del texto
    sintomas_detectados = extract_symptoms(request.query)

    if not sintomas_detectados:
        # Si no detecto sintomas, devuelve los primeros 6 productos disponibles
        products = (
            db.query(Product)
            .filter(Product.activo == True, Product.disponible == True)
            .limit(6)
            .all()
        )
        results = []
        for p in products:
            score, alertas = calculate_score(p, [], request.perfil)
            results.append(SearchResultItem(
                producto=_product_to_detail(p),
                score=score,
                alertas=alertas
            ))
        return SearchResult(
            results=results,
            sintomas_detectados=[],
            total=len(results)
        )

    # PASO 2 — Buscar sintomas en la DB que hagan match
    matching_symptom_ids: set[int] = set()
    for sym_text in sintomas_detectados:
        symptoms = (
            db.query(Symptom)
            .filter(Symptom.nombre_normalizado.contains(sym_text))
            .all()
        )
        for s in symptoms:
            matching_symptom_ids.add(s.id)

    # PASO 3 — Obtener productos que tengan esos sintomas
    if matching_symptom_ids:
        product_ids = (
            db.query(ProductSymptom.producto_id)
            .filter(ProductSymptom.sintoma_id.in_(matching_symptom_ids))
            .distinct()
            .all()
        )
        ids = [row[0] for row in product_ids]
        products = (
            db.query(Product)
            .filter(Product.id.in_(ids), Product.activo == True)
            .all()
        )
    else:
        # Fallback: buscar por nombre si no hubo match en sintomas
        products = (
            db.query(Product)
            .filter(Product.activo == True)
            .all()
        )

    # PASO 4 — Calcular score para cada producto
    results: list[SearchResultItem] = []
    for product in products:
        score, alertas = calculate_score(product, sintomas_detectados, request.perfil)
        results.append(SearchResultItem(
            producto=_product_to_detail(product),
            score=score,
            alertas=alertas
        ))

    # PASO 5 — Ordenar por score descendente
    results.sort(key=lambda r: r.score, reverse=True)

    return SearchResult(
        results=results,
        sintomas_detectados=sintomas_detectados,
        total=len(results)
    )
