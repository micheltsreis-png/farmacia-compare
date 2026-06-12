import httpx
from urllib.parse import quote
from .classificador import classificar

BASE = "https://www.paguemenos.com.br"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json",
}

async def buscar_pague_menos(medicamento: str) -> dict:
    busca_url = f"{BASE}/busca?q={quote(medicamento)}"
    api_url = f"{BASE}/api/catalog_system/pub/products/search/?ft={quote(medicamento)}&_from=0&_to=0"
    try:
        async with httpx.AsyncClient(timeout=15, follow_redirects=True) as client:
            res = await client.get(api_url, headers=HEADERS)

        if res.status_code not in (200, 206):
            return {"farmacia": "Pague Menos", "produto": None, "preco": None, "link": busca_url}

        data = res.json()
        if not data:
            return {"farmacia": "Pague Menos", "produto": None, "preco": None, "link": busca_url}

        produto = data[0]
        nome = produto.get("productName", medicamento)
        brand = produto.get("brand", "")
        link = f"{BASE}/{produto.get('linkText', '')}/p"

        items = produto.get("items", [{}])
        sellers = items[0].get("sellers", [{}]) if items else [{}]
        oferta = sellers[0].get("commertialOffer", {}) if sellers else {}
        preco = oferta.get("Price") or oferta.get("ListPrice")

        return {
            "farmacia": "Pague Menos", "produto": nome, "brand": brand,
            "preco": preco, "link": link, "tipo": classificar(nome, brand),
        }

    except Exception:
        return {"farmacia": "Pague Menos", "produto": None, "brand": None, "preco": None, "link": busca_url, "tipo": None}
