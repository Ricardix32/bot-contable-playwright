from loguru import logger
from playwright.sync_api import Page, expect, sync_playwright, TimeoutError as PwTimeoutError

URL_PORTAL = "https://saucedemo.com/"


def iniciar_sesion(page: Page, usuario: str, clave: str) -> None:
    """Inicia sesión usando locators por atributos."""
    page.goto(URL_PORTAL)
    logger.success("Paso 1: Portal cargado")

    try:
        page.locator('#user-name').fill(usuario)
        page.locator('#password').fill(clave)
        page.locator('#login-button').click()

        page.locator(
            'div[class="inventory_list"]').wait_for(state='visible', timeout=100)
        logger.success("Sesión iniciada correctamente.")

    except PwTimeoutError:
        logger.error("Error: La lista de productos no se cargó a tiempo.")
        raise

    except Exception as e:
        logger.exception(f"Error inesperado durante el inicio de sesión: {e}")
        raise


def seleccionar_items_catalogo(page: Page, items: list[str]) -> None:
    """Selecciona items del catálogo usando locators por texto."""
    for item in items:
        try:
            # encontramos el div del item por su texto
            card = page.locator('.inventory_item').filter(has_text=item)
            card.wait_for(state='visible', timeout=100)

            # presionamos el botón de agregar al carrito dentro del div
            card.locator(
                'button[name^="add-to-cart"]').click()
            logger.success(f"Item '{item}' seleccionado.")
        except PwTimeoutError:
            logger.error(f"Error: Item '{item}' no visible a tiempo.")
        except Exception as e:
            logger.exception(f"Error inesperado al seleccionar '{item}': {e}")


def ingresar_al_carrito(page: Page) -> None:
    """Navega al carrito de compras."""
    try:
        page.locator('#shopping_cart_container a').click()
        page.locator('div[class="cart_list"]').wait_for(
            state='visible', timeout=100)
        logger.success("Navegación al carrito exitosa.")
    except PwTimeoutError:
        logger.error("Error: Carrito no visible a tiempo.")
    except Exception as e:
        logger.exception(f"Error inesperado al ingresar al carrito: {e}")


def hacer_checkout(page: Page, nombre: str, apellido: str, codigo_postal: str) -> None:
    """Realiza el proceso de checkout."""
    try:
        page.locator('#checkout').click()

        page.locator('#checkout_info_container').wait_for(
            state='visible', timeout=100)
        logger.success("Checkout iniciado.")

        page.locator('#first-name').fill(nombre)
        page.locator('#last-name').fill(apellido)
        page.locator('#postal-code').fill(codigo_postal)

        # Presionamos el botón de continuar
        logger.info("Checkout Completado.")
        page.locator('#continue').click()

        page.locator('.summary_info').wait_for(
            state='visible', timeout=100)
        logger.success("Resumen de checkout visible.")

        page.locator('#finish').click()
        page.locator('#checkout_complete_container').wait_for(
            state='visible', timeout=100)
        logger.success("Compra finalizada. Volviendo a la página principal.")
        page.locator('#back-to-products').click()

    except PwTimeoutError:
        logger.error("Error: Información de resumen no visible a tiempo.")
    except Exception as e:
        logger.exception(f"Error inesperado durante el checkout: {e}")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = browser.new_page()

        iniciar_sesion(page, usuario="standard_user", clave="secret"
                       "_sauce")

        seleccionar_items_catalogo(
            page, items=["Sauce Labs Backpack", "Sauce Labs Bike Light"])

        ingresar_al_carrito(page)

        hacer_checkout(page, nombre="John", apellido="Doe",
                       codigo_postal="12345")

        browser.close()
        logger.info("Navegador cerrado.")
