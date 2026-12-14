from playwright.sync_api import sync_playwright
from bot.bot_extras import bot_wait_between_selectors


def probar_login(usuario: str, clave: str) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # Selectores de atributos en acción
        page.locator('input[data-test="username"]').fill(usuario)
        page.locator('input[type="password"]').fill(clave)
        page.locator('input[name="login-button"]').click()

        # Carrera: índice 0 = mensaje de error, índice 1 = lista de productos
        selectores = [
            'h3[data-test="error"]',
            'div[class*="inventory_list"]',
        ]
        ganador = bot_wait_between_selectors(page, selectores, timeout_ms=5000)

        if ganador == 0:
            print(
                f"[ÍNDICE 0] Login fallido: {page.locator(selectores[0]).inner_text()}")
        else:
            print("[ÍNDICE 1] Login exitoso: inventario cargado.")

        browser.close()


if __name__ == "__main__":
    # Debe devolver 0 al instante
    probar_login("standard_user", "clave_mala")
    # Debe devolver 1 al instante
    probar_login("standard_user", "secret_sauce")
