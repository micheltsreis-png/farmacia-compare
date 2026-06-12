"""
Classifica medicamento como 'generico', 'similar' ou 'referencia'
com base no nome do produto e na marca (brand).
"""

FABRICANTES_GENERICOS = {
    "ems", "medley", "eurofarma", "prati-donaduzzi", "prati donaduzzi",
    "germed", "sandoz", "biolab", "neo química", "neo quimica",
    "teuto", "vitamedic", "ranbaxy", "pharlab", "legrand", "multilab",
    "union química", "union quimica", "hipolabor", "pharmakern",
    "brainfarma", "neofarma", "globo", "cimed", "neo química farmacêutica",
    "belfar", "sobral", "cristália", "cristalia",
}

FABRICANTES_REFERENCIA = {
    "bayer", "sanofi", "novartis", "pfizer", "johnson", "astrazeneca",
    "gsk", "roche", "abbott", "msd", "boehringer", "takeda", "hypera",
    "aché", "ache", "mantecorp", "bergamo", "natulab", "apsen",
    "zodiac", "bionovis", "libbs", "merck",
}


def classificar(nome_produto: str, brand: str) -> str:
    nome_lower = (nome_produto or "").lower()
    brand_lower = (brand or "").lower()

    # Por lei brasileira, genérico deve conter "genérico" no nome
    if "genérico" in nome_lower or "generico" in nome_lower:
        return "generico"

    # Fabricante genérico conhecido
    for fab in FABRICANTES_GENERICOS:
        if fab in brand_lower or fab in nome_lower:
            return "generico"

    # Fabricante de referência conhecido
    for fab in FABRICANTES_REFERENCIA:
        if fab in brand_lower:
            return "referencia"

    return "similar"
