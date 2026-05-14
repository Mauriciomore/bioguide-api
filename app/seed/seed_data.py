"""
Script para cargar los datos demo en la base de datos.
Corre UNA VEZ para tener datos con que probar.
Uso: python -m app.seed.seed_data
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from database import SessionLocal, Base, engine
import app.models  # registrar todos los modelos
from app.models.category import Category
from app.models.product import Product, ProductImage
from app.models.ingredient import Ingredient, ProductIngredient
from app.models.symptom import Symptom, ProductSymptom
from app.models.contraindication import Contraindication, RiskLevel
from app.models.drug_interaction import DrugInteraction

Base.metadata.create_all(bind=engine)

def seed():
    db = SessionLocal()
    try:
        # Si ya hay datos, no volver a insertar
        if db.query(Category).count() > 0:
            print("La base de datos ya tiene datos. Omitiendo seed.")
            return

        print("Insertando categorias...")
        cats = {
            "suplementos": Category(nombre="Suplementos", icono="💊", descripcion="Vitaminas y suplementos naturales"),
            "spa":         Category(nombre="Spa & Relax", icono="🧘", descripcion="Productos para relajacion y spa"),
            "shampoos":    Category(nombre="Shampoos",    icono="🌱", descripcion="Shampoos naturales"),
            "alimentos":   Category(nombre="Alimentos",   icono="🥗", descripcion="Alimentos funcionales saludables"),
        }
        for cat in cats.values():
            db.add(cat)
        db.flush()  # asigna IDs

        print("Insertando ingredientes...")
        ings = {
            "castano":   Ingredient(nombre="Castaño de Indias", beneficios="Tonico venoso, reduce inflamacion"),
            "centella":  Ingredient(nombre="Centella Asiatica",  beneficios="Regenera tejido conectivo venoso"),
            "vitc":      Ingredient(nombre="Vitamina C",         beneficios="Antioxidante, sintesis de colageno"),
            "rutina":    Ingredient(nombre="Rutina",             beneficios="Fortalece los capilares"),
            "moringa":   Ingredient(nombre="Moringa",            beneficios="Regula glucosa, antiinflamatorio"),
            "nopal":     Ingredient(nombre="Nopal",              beneficios="Reduce absorcion de azucares"),
            "canela":    Ingredient(nombre="Canela Ceylon",      beneficios="Mejora sensibilidad a insulina"),
            "stevia":    Ingredient(nombre="Stevia",             beneficios="Endulzante natural sin glucosa"),
            "ashwag":    Ingredient(nombre="Ashwagandha KSM-66", beneficios="Adaptogeno, reduce cortisol"),
            "ginseng":   Ingredient(nombre="Ginseng Rojo",       beneficios="Energia, sistema inmune"),
            "complb":    Ingredient(nombre="Complejo B",         beneficios="Metabolismo energetico"),
            "zinc":      Ingredient(nombre="Zinc",               beneficios="Inmunidad, sintesis proteica"),
            "magnesio":  Ingredient(nombre="Magnesio",           beneficios="Relajacion muscular, sueno"),
            "lavanda":   Ingredient(nombre="Aceite de Lavanda",  beneficios="Calmante, ansiolítico"),
            "sal":       Ingredient(nombre="Sales del Himalaya", beneficios="Remineralizante, relajante"),
            "manzanilla":Ingredient(nombre="Manzanilla",         beneficios="Antiinflamatorio, sedante suave"),
            "eucalipto": Ingredient(nombre="Eucalipto",          beneficios="Descongestionante"),
            "biotina":   Ingredient(nombre="Biotina",            beneficios="Fortalece cabello, reduce caida"),
            "romero":    Ingredient(nombre="Aceite de Romero",   beneficios="Estimula circulacion capilar"),
            "ortiga":    Ingredient(nombre="Extracto de Ortiga", beneficios="Reduce produccion de sebo"),
            "keratina":  Ingredient(nombre="Keratina Vegetal",   beneficios="Repara y fortalece la fibra"),
            "colageno":  Ingredient(nombre="Colageno Marino",    beneficios="Tipos I y III, alta absorcion"),
            "hialuro":   Ingredient(nombre="Acido Hialuronico",  beneficios="Hidratacion profunda"),
        }
        for ing in ings.values():
            db.add(ing)
        db.flush()

        print("Insertando sintomas...")
        _base = "https://placehold.co/400x400/2E7D32/FFFFFF/png?text="
        syms = {}
        symptom_data = [
            ("Varices",           "varices"),
            ("Circulacion",       "circulacion"),
            ("Piernas cansadas",  "piernas cansadas"),
            ("Inflamacion",       "inflamacion"),
            ("Edema",             "edema"),
            ("Glucosa alta",      "glucosa alta"),
            ("Diabetes",          "diabetes"),
            ("Resistencia insulina","resistencia insulina"),
            ("Cansancio",         "cansancio"),
            ("Fatiga cronica",    "fatiga cronica"),
            ("Estres",            "estres"),
            ("Ansiedad",          "ansiedad"),
            ("Insomnio",          "insomnio"),
            ("Sistema inmune",    "sistema inmune"),
            ("Caida de cabello",  "caida de cabello"),
            ("Cabello debil",     "cabello debil"),
            ("Dolor articular",   "dolor articular"),
            ("Piel flacida",      "piel flacida"),
            ("Arrugas",           "arrugas"),
            ("Unas quebradizas",  "unas quebradizas"),
        ]
        for nombre, normalizado in symptom_data:
            s = Symptom(nombre=nombre, nombre_normalizado=normalizado)
            db.add(s)
            syms[normalizado] = s
        db.flush()

        print("Insertando productos...")

        # ── My Sir-Q ───────────────────────────────────────────────────
        mysirq = Product(
            nombre="My Sir-Q Caps", sku="MSQ-001", marca="BioGuide Labs",
            categoria_id=cats["suplementos"].id, precio=45.99,
            descripcion="Suplemento natural para la circulacion y varices",
            descripcion_larga=(
                "My Sir-Q es un suplemento a base de castaño de indias y centella "
                "asiatica para mejorar la circulacion venosa y reducir varices."
            ),
            imagen_principal=f"{_base}My+Sir-Q", disponible=True, stock=48,
            modo_uso="1 capsula 2 veces al dia con las comidas. Minimo 3 meses.",
            advertencias="Mantener fuera del alcance de ninos. No exceder dosis.",
        )
        db.add(mysirq)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=mysirq.id, ingrediente_id=ings["castano"].id),
            ProductIngredient(producto_id=mysirq.id, ingrediente_id=ings["centella"].id),
            ProductIngredient(producto_id=mysirq.id, ingrediente_id=ings["vitc"].id),
            ProductIngredient(producto_id=mysirq.id, ingrediente_id=ings["rutina"].id),
            ProductSymptom(producto_id=mysirq.id, sintoma_id=syms["varices"].id,        relevancia=5),
            ProductSymptom(producto_id=mysirq.id, sintoma_id=syms["circulacion"].id,    relevancia=5),
            ProductSymptom(producto_id=mysirq.id, sintoma_id=syms["piernas cansadas"].id, relevancia=4),
            ProductSymptom(producto_id=mysirq.id, sintoma_id=syms["inflamacion"].id,    relevancia=3),
            ProductSymptom(producto_id=mysirq.id, sintoma_id=syms["edema"].id,          relevancia=3),
            Contraindication(producto_id=mysirq.id, condicion="embarazo",          riesgo=RiskLevel.alto,  descripcion="Puede estimular contracciones."),
            Contraindication(producto_id=mysirq.id, condicion="hipertension severa",riesgo=RiskLevel.medio, descripcion="Usar con precaucion medica."),
            DrugInteraction(producto_id=mysirq.id, medicamento="warfarina", riesgo=RiskLevel.alto,  descripcion="Potencia efecto anticoagulante. Riesgo de sangrado."),
            DrugInteraction(producto_id=mysirq.id, medicamento="aspirina",  riesgo=RiskLevel.medio, descripcion="Efecto anticoagulante aditivo. Monitorear."),
        ])

        # ── Suker Juice ────────────────────────────────────────────────
        suker = Product(
            nombre="Suker Juice", sku="SKJ-002", marca="BioGuide Labs",
            categoria_id=cats["suplementos"].id, precio=38.50,
            descripcion="Jugo funcional para el control glucemico natural",
            descripcion_larga=(
                "Formula liquida con moringa, nopal y canela. Apoya el control "
                "de glucosa en sangre. Complemento en planes de nutricion."
            ),
            imagen_principal=f"{_base}Suker+Juice", disponible=True, stock=32,
            modo_uso="30 ml en agua, 30 min antes del desayuno. Agitar antes de usar.",
            advertencias="No reemplaza el tratamiento medico. Refrigerar una vez abierto.",
        )
        db.add(suker)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=suker.id, ingrediente_id=ings["moringa"].id),
            ProductIngredient(producto_id=suker.id, ingrediente_id=ings["nopal"].id),
            ProductIngredient(producto_id=suker.id, ingrediente_id=ings["canela"].id),
            ProductIngredient(producto_id=suker.id, ingrediente_id=ings["stevia"].id),
            ProductSymptom(producto_id=suker.id, sintoma_id=syms["glucosa alta"].id,        relevancia=5),
            ProductSymptom(producto_id=suker.id, sintoma_id=syms["diabetes"].id,            relevancia=5),
            ProductSymptom(producto_id=suker.id, sintoma_id=syms["resistencia insulina"].id,relevancia=4),
            ProductSymptom(producto_id=suker.id, sintoma_id=syms["cansancio"].id,           relevancia=2),
            Contraindication(producto_id=suker.id, condicion="hipoglucemia", riesgo=RiskLevel.alto,  descripcion="Puede bajar aun mas la glucemia."),
            Contraindication(producto_id=suker.id, condicion="embarazo",     riesgo=RiskLevel.medio, descripcion="Consultar con medico."),
            DrugInteraction(producto_id=suker.id, medicamento="metformina", riesgo=RiskLevel.medio, descripcion="Efecto hipoglucemiante aditivo. Monitorear glucosa."),
            DrugInteraction(producto_id=suker.id, medicamento="insulina",   riesgo=RiskLevel.alto,  descripcion="Puede potenciar efecto de la insulina. Control estricto requerido."),
        ])

        # ── FT-Elym ────────────────────────────────────────────────────
        ftelym = Product(
            nombre="FT-Elym", sku="FTE-003", marca="BioGuide Labs",
            categoria_id=cats["suplementos"].id, precio=52.00,
            descripcion="Formula para energia, vitalidad y sistema inmune",
            descripcion_larga=(
                "Complejo adaptogeno con Ashwagandha y Ginseng. Combate el "
                "cansancio cronico y fortalece el sistema inmunologico."
            ),
            imagen_principal=f"{_base}FT-Elym", disponible=True, stock=60,
            modo_uso="1 capsula en el desayuno. En estres alto, 2 capsulas.",
            advertencias="No combinar con estimulantes. Si hay palpitaciones, reducir dosis.",
        )
        db.add(ftelym)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=ftelym.id, ingrediente_id=ings["ashwag"].id),
            ProductIngredient(producto_id=ftelym.id, ingrediente_id=ings["ginseng"].id),
            ProductIngredient(producto_id=ftelym.id, ingrediente_id=ings["complb"].id),
            ProductIngredient(producto_id=ftelym.id, ingrediente_id=ings["zinc"].id),
            ProductIngredient(producto_id=ftelym.id, ingrediente_id=ings["magnesio"].id),
            ProductSymptom(producto_id=ftelym.id, sintoma_id=syms["cansancio"].id,     relevancia=5),
            ProductSymptom(producto_id=ftelym.id, sintoma_id=syms["fatiga cronica"].id,relevancia=5),
            ProductSymptom(producto_id=ftelym.id, sintoma_id=syms["estres"].id,        relevancia=4),
            ProductSymptom(producto_id=ftelym.id, sintoma_id=syms["insomnio"].id,      relevancia=3),
            ProductSymptom(producto_id=ftelym.id, sintoma_id=syms["sistema inmune"].id,relevancia=4),
            Contraindication(producto_id=ftelym.id, condicion="hipotiroidismo", riesgo=RiskLevel.medio, descripcion="Ashwagandha puede afectar funcion tiroidea."),
            Contraindication(producto_id=ftelym.id, condicion="embarazo",       riesgo=RiskLevel.alto,  descripcion="Ashwagandha contraindicado en embarazo."),
            DrugInteraction(producto_id=ftelym.id, medicamento="levotiroxina",    riesgo=RiskLevel.medio, descripcion="Puede alterar niveles de hormona tiroidea. Monitorear TSH."),
            DrugInteraction(producto_id=ftelym.id, medicamento="benzodiazepinas", riesgo=RiskLevel.bajo,  descripcion="Efecto sedante potencialmente aditivo."),
        ])

        # ── BioRelax Spa Kit ───────────────────────────────────────────
        spa = Product(
            nombre="BioRelax Spa Kit", sku="BRS-004", marca="BioGuide Spa",
            categoria_id=cats["spa"].id, precio=75.00,
            descripcion="Kit aromaterapia y sales de bano para relajacion profunda",
            descripcion_larga="Aceites esenciales terapeuticos, sales del Himalaya y bombas de bano.",
            imagen_principal=f"{_base}BioRelax+Spa", disponible=True, stock=20,
            modo_uso="Agregar sales al bano tibio. Difundir aceites 30 min.",
            advertencias="Solo uso externo. Evitar contacto con ojos.",
        )
        db.add(spa)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=spa.id, ingrediente_id=ings["lavanda"].id),
            ProductIngredient(producto_id=spa.id, ingrediente_id=ings["sal"].id),
            ProductIngredient(producto_id=spa.id, ingrediente_id=ings["manzanilla"].id),
            ProductIngredient(producto_id=spa.id, ingrediente_id=ings["eucalipto"].id),
            ProductSymptom(producto_id=spa.id, sintoma_id=syms["estres"].id,   relevancia=5),
            ProductSymptom(producto_id=spa.id, sintoma_id=syms["ansiedad"].id, relevancia=5),
            ProductSymptom(producto_id=spa.id, sintoma_id=syms["insomnio"].id, relevancia=4),
            Contraindication(producto_id=spa.id, condicion="alergia a aceites esenciales", riesgo=RiskLevel.medio, descripcion="Hacer prueba de parche antes."),
        ])

        # ── BioShampoo ─────────────────────────────────────────────────
        shampoo = Product(
            nombre="BioShampoo Anticaida", sku="BSH-005", marca="BioGuide Hair",
            categoria_id=cats["shampoos"].id, precio=28.99,
            descripcion="Shampoo natural con biotina y romero para caida del cabello",
            descripcion_larga="Formula sin sulfatos con biotina, romero y ortiga.",
            imagen_principal=f"{_base}BioShampoo", disponible=True, stock=85,
            modo_uso="Aplicar, masajear 2-3 minutos y enjuagar. Usar diariamente.",
            advertencias="Solo uso externo. Si ocurre irritacion, suspender.",
        )
        db.add(shampoo)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=shampoo.id, ingrediente_id=ings["biotina"].id),
            ProductIngredient(producto_id=shampoo.id, ingrediente_id=ings["romero"].id),
            ProductIngredient(producto_id=shampoo.id, ingrediente_id=ings["ortiga"].id),
            ProductIngredient(producto_id=shampoo.id, ingrediente_id=ings["keratina"].id),
            ProductSymptom(producto_id=shampoo.id, sintoma_id=syms["caida de cabello"].id, relevancia=5),
            ProductSymptom(producto_id=shampoo.id, sintoma_id=syms["cabello debil"].id,    relevancia=5),
            Contraindication(producto_id=shampoo.id, condicion="alergia al romero", riesgo=RiskLevel.medio, descripcion="Evitar si eres alergico al romero."),
        ])

        # ── BioColageno Pro ────────────────────────────────────────────
        colageno = Product(
            nombre="BioColageno Pro", sku="BCP-006", marca="BioGuide Nutrition",
            categoria_id=cats["alimentos"].id, precio=42.00,
            descripcion="Colageno hidrolizado tipo I y III con vitamina C",
            descripcion_larga="Colageno marino hidrolizado con acido hialuronico y biotina.",
            imagen_principal=f"{_base}BioColageno", disponible=True, stock=40,
            modo_uso="1 medida (10g) en agua o batido. Preferiblemente en ayunas.",
            advertencias="Origen marino. Ver alergenos. Conservar en lugar fresco.",
        )
        db.add(colageno)
        db.flush()
        db.add_all([
            ProductIngredient(producto_id=colageno.id, ingrediente_id=ings["colageno"].id),
            ProductIngredient(producto_id=colageno.id, ingrediente_id=ings["vitc"].id),
            ProductIngredient(producto_id=colageno.id, ingrediente_id=ings["hialuro"].id),
            ProductIngredient(producto_id=colageno.id, ingrediente_id=ings["biotina"].id),
            ProductSymptom(producto_id=colageno.id, sintoma_id=syms["dolor articular"].id, relevancia=4),
            ProductSymptom(producto_id=colageno.id, sintoma_id=syms["piel flacida"].id,    relevancia=5),
            ProductSymptom(producto_id=colageno.id, sintoma_id=syms["arrugas"].id,         relevancia=5),
            ProductSymptom(producto_id=colageno.id, sintoma_id=syms["unas quebradizas"].id,relevancia=4),
            Contraindication(producto_id=colageno.id, condicion="alergia a mariscos", riesgo=RiskLevel.alto, descripcion="Origen marino. Contraindicado en alergicos a pescado."),
        ])

        db.commit()
        print("OK: Seed completado exitosamente.")
        print(f"   Categorias: {db.query(Category).count()}")
        print(f"   Productos:  {db.query(Product).count()}")
        print(f"   Sintomas:   {db.query(Symptom).count()}")

    except Exception as e:
        db.rollback()
        print(f"ERROR en seed: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed()
