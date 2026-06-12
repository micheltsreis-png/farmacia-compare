import re
import json
from urllib.parse import quote
from playwright.async_api import async_playwright

BASE = "https://www.drogaraia.com.br"

async def buscar_raia(medicamento: str) -> dict:
    busca_url = f"{BASE}/busca?q={quote(medicamento)}"
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
                viewport={"width": 1280, "height": 800},
                locale="pt-BR",
            )
            # Intercepta respostas da API VTEX
            produto_json = {}

            async def interceptar(response):
                if "catalog_system/pub/products/search" in response.url and response.status in (200, 206):
                    try:
                        body = await response.json()
                        if body and not produto_json:
                            produto_json.update(body[0])
                    except Exception:
                        pass

            page = await context.new_page()
            page.on("response", interceptar)
            await page.goto(busca_url, wait_until="domcontentloaded", timeout=25000)
            await page.wait_for_timeout(4000)
            await browser.close()

        if produto_json:
            nome = produto_json.get("productName", medicamento)
            link = f"{BASE}/{produto_json.get('linkText', '')}/p"
            items = produto_json.get("items", [{}])
            sellers = items[0].get("sellers", [{}]) if items else [{}]
            oferta = sellers[0].get("commertialOffer", {}) if sellers else {}
            preco = oferta.get("Price") or oferta.get("ListPrice")
            return {"farmacia": "Raia", "produto": nome, "preco": preco, "link": link}

        # Fallback: tenta extrair preço via regex no HTML renderizado
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0",
                locale="pt-BR",
            )
            page = await context.new_page()
            await page.goto(busca_url, wait_until="domcontentloaded", timeout=25000)
            await page.wait_for_timeout(5000)
            html = await page.content()
            await browser.close()

        precos = re.findall(r'R\$\s*([\d]+[,.][\d]+)', html)
        if precos:
            preco = float(precos[0].replace(".", "").replace(",", "."))
            return {"farmacia": "Raia", "produto": medicamento, "preco": preco, "link": busca_url}

        return {"farmacia": "Raia", "produto": None, "preco": None, "link": busca_url}

    except Exception:
        return {"farmacia": "Raia", "produto": None, "preco": None, "link": busca_url}
