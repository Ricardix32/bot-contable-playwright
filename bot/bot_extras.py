from playwright.sync_api import Frame, Locator, Page, TimeoutError as PwTimeoutError


def bot_wait_between_selectors(
    page: Page | Frame,
    selector_list: list[str],
    timeout_ms: int = 15000,
) -> int:
    """Espera en paralelo a que aparezca cualquiera de los selectores
    y retorna el índice del primero que se vuelve visible.
    """
    if not selector_list:
        raise ValueError("selector_list no puede estar vacía")

    locators: list[Locator] = [page.locator(sel) for sel in selector_list]

    # Encadenamos todos los locators con .or_() para esperar en paralelo
    combinado = locators[0]
    for loc in locators[1:]:
        combinado = combinado.or_(loc)

    try:
        combinado.first.wait_for(state="visible", timeout=timeout_ms)
    except PwTimeoutError as exc:
        raise TimeoutError(
            f"Ningún selector apareció en {timeout_ms} ms: {selector_list}"
        ) from exc

    # Identificamos cuál fue el ganador
    for idx, loc in enumerate(locators):
        if loc.first.is_visible():
            return idx

    raise TimeoutError("Un selector apareció pero dejó de ser visible.")
