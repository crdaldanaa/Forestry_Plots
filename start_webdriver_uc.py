import undetected_chromedriver as uc
import time
import os


def path_download(driver, ruta):
    driver.command_executor._commands["send_chrome_command"] = (
        "POST", "/session/$sessionId/chromium/send_command")
    params = {
        "cmd": "Page.setDownloadBehavior",
        "params": {
            "behavior": "allow",
            "downloadPath": os.path.abspath(ruta)
        }
    }
    driver.execute("send_chrome_command", params)


def start_webdriver(headless=False, pos="derecha", descargas=None):
    options = uc.ChromeOptions()
    # Desactivar guardado de credenciales
    options.add_argument("--password-store=basic")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        }
    )

    driver = uc.Chrome(
        options=options,
        headless=headless,
        log_level=3,
    )

    # Configurar carpeta de descargas
    if descargas:
        path_download(driver, descargas)
    # Posicionar la ventana según corresponda
    if not headless:
        # Maximizar ventana
        driver.maximize_window()
        if pos != "maximizada":
            # Obtener resolución de la ventana
            ancho, alto = driver.get_window_size().values()
            if pos == "izquierda":
                driver.set_window_rect(x=0, y=0, width=ancho//2, height=alto)
            elif pos == "derecha":
                driver.set_window_rect(
                    x=ancho//2, y=0, width=ancho//2, height=alto)
    return driver
