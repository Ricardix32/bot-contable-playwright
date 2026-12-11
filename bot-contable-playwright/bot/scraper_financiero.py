import csv
from pathlib import Path
from playwright.sync_api import Page, sync_playwright

URL_PORTAL = "https://demo.applitools.com/"
OUTPUT_DIR = Path("output")


def iniciar_sesion(page: Page, usuario: str, clave: str) -> None:
    """Inicia sesión usando locators por ID."""
    page.goto(URL_PORTAL)
    page.locator("#username").fill(usuario)
    page.locator("#password").fill(clave)
    page.locator("#log-in").click()

    # Espera automática a que la tabla financiera sea visible
    page.locator("#transactionsTable").wait_for(state="visible")


def extraer_transacciones(page: Page) -> list[dict[str, str]]:
    """Extrae filas de la tabla financiera usando combinadores CSS."""
    filas = page.locator("#transactionsTable > tbody > tr").all()
    registros: list[dict[str, str]] = []

    for fila in filas:
        registro = {
            "estado": fila.locator("td:nth-child(1)").inner_text().strip(),
            "fecha": fila.locator("td:nth-child(2)").inner_text().strip(),
            "descripcion": fila.locator("td:nth-child(3)").inner_text().strip(),
            "categoria": fila.locator("td:nth-child(4)").inner_text().strip(),
            "monto": fila.locator("td:nth-child(5)").inner_text().strip(),
        }
        registros.append(registro)

    return registros


def guardar_csv(registros: list[dict[str, str]], nombre_archivo: str) -> Path:
    """Exporta los registros extraídos a CSV."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    ruta = OUTPUT_DIR / nombre_archivo

    with ruta.open(mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=registros[0].keys())
        escritor.writeheader()
        escritor.writerows(registros)

    return ruta


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        iniciar_sesion(page, usuario="analista_latam", clave="demo123")
        transacciones = extraer_transacciones(page)
        ruta_csv = guardar_csv(transacciones, "transacciones_acme.csv")

        print(f"Extraídas {len(transacciones)} transacciones en: {ruta_csv}")
        browser.close()


if __name__ == "__main__":
    main()