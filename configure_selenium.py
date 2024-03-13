from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import re
import time


def iniciar_edge():
    """Iniciar Egde con los parámetros indicados y devuelve el driver"""

    # Instalar la versión de Edgedriver correspondiente. Devuelve la ruta completa
    # LOG_LEVEL para tener una sálida limpia en la términal
    ruta = EdgeChromiumDriverManager().install()

    # Opciones Edge
    options = Options()  # Instanciar opciones Edge
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0"
    # Definir user agent personalizadp
    options.add_argument(f"user-agent={user_agent}")
    # Configurar el alto y ancho de la ventana de Edge
    options.add_argument("--window-size=970,1080")
    # options.add_argument("--headless")  # Ejecutar Edge sin abrir la ventana
    # Maximimizar la ventana (solo 1)
    options.add_argument("--start-maximized")
    # Desabilita la politica del mismo origen o Same Origin Policy
    options.add_argument("--disable-web-security")
    # Deshabilitar las extensiones
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    # Deshabilitar las notificaciones
    options.add_argument("--disable-notifications")
    # Ignorar el aviso "Su conexión no es privada"
    options.add_argument("--disable-certificate-errors")
    options.add_argument("--no-sandbox")  # Deshabilitar el modo sandbox
    options.add_argument("--log-level=3")  # No mostrar nada en la terminal
    # Desactiva aviso de "contenido no seguro"
    options.add_argument("--allow-running-insecure-content")
    # Desactiva aviso de traducción
    options.add_argument("--disable-translate")
    # Evita el aviso de que Edge no es el navegador por defecto
    options.add_argument("--no-default-browser-check")
    # Evita la ejecución de ciertas tareas que se realizan la primera vez que se ejecuta el navegador
    options.add_argument("--no-first-run")
    # No usa proxy, sino conexiones directas
    options.add_argument("--no-proxy-server")
    # Evita que selenium
    options.add_argument("--disable-blink-features=AutomationControlled")
    # Desactivar la sincronización del perfil
    # options.add_argument("--disable-sync")
    options.add_argument("--guest")

    # PARAMETROS A OMITIR EN EL INICIO DE EDGEDRIVER
    exp_opt = [
        # Ignorar que no muestre la notificación de "Un software automatizado...."
        'enable-automation',
        'ignore-certificate-errors',  # Ignorar errores de certificados
        'enable-logging'  # Ignorar mensaje DevTools listening...
    ]
    options.add_experimental_option('excludeSwitches', exp_opt)

    # PARAMETROS QUE DEFINEN PREFERENCIA DE EGDEDRIVER
    prefs = {
        # Notificaciones: 0 = preguntar | 1=Permitir | 2=No permitir
        "profile.default_content_setting_values.notifications": 2,
        # Definir idioma del navegador
        "intl.accept_languages": "es-ES,es",
        # Evitar que pregunte si queremos que guarde la contraseña al loggearse
        "credentials_enable_service": False
    }
    options.add_experimental_option('prefs', prefs)

    # Instanciamos el serviciode EdgeDriver
    s = Service(ruta)
    # Instanciamos Webdriver de Selenium con Edge
    # Añadimos el argumento options con las configuraciones previamente realizadas
    driver = webdriver.Edge(service=s, options=options)
    # Posicionar la ventana en una cordenada (0,0 en este caso)
    driver.set_window_position(0, 0)
    # Devolvemos el driver
    return driver

# div.nombreid """Busca un atributo por id"""
# price_now = driver.find_element(By.ID, "div.ui-pdp-price__second-line").text """Buscar por nombre id"""


# MAIN
if __name__ == '__main__':
    driver = iniciar_edge()
    driver.quit()
