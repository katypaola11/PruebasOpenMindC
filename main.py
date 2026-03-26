from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

#Configuración
service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)
wait = WebDriverWait(driver, 5)

EMAIL = "katita23@gmail.com"
PASSWORD = "katita23"

def intentar(func, nombre):
    for i in range(2):
        try:
            func()
            print(f"{nombre}: PASSED")
            return
        except Exception as e:
            print(f"{nombre} falló intento {i+1}")
            if i == 1:
                print(f"{nombre}: FAILED")
            time.sleep(2)

# PRUEBA 1 - LOGIN
def prueba_login():
    driver.get("http://localhost:4200/login")

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[formControlName='email']")))

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='email']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='email']").send_keys(EMAIL)

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='password']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='password']").send_keys(PASSWORD)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    wait.until(EC.url_changes("http://localhost:4200/login"))

# PRUEBA 2 - REGISTRO
def prueba_registro():
    driver.get("http://localhost:4200/registro")

    email_unico = f"test_{random.randint(1000,9999)}@openmind.com"

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[formControlName='email']")))

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='email']").send_keys(email_unico)
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='password']").send_keys("123456")
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='nombreCompleto']").send_keys("Usuario Test")

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='ocupacion']").send_keys("Estudiante")
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='edad']").send_keys("22")

    driver.find_element(By.CSS_SELECTOR, "textarea[formControlName='intereses']").send_keys("Tecnologia")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))


# PRUEBA 3 - CATÁLOGO
def prueba_catalogo():
    driver.get("http://localhost:4200/catalogo")

    buscador = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "input[placeholder*='Buscar']")
    ))

    libros = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".libro-card")))
    print("Libros encontrados:", len(libros))

    buscador.clear()
    buscador.send_keys("sol")


# PRUEBA 4 - REGISTRO LIBRO 

def prueba_libro():
    driver.get("http://localhost:4200/registro-libros")

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[formControlName='titulo']")))

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='titulo']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='titulo']").send_keys("Libro Test")

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='autor']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='autor']").send_keys("Autor Test")

    # selector correcto
    driver.find_element(By.CSS_SELECTOR, "textarea[formControlName='descripcion']").send_keys("Prueba Selenium")

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='paginas']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='paginas']").send_keys("100")

    driver.find_element(By.CSS_SELECTOR, "input[formControlName='stock']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[formControlName='stock']").send_keys("2")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))


# PRUEBA 5 - NAVEGACIÓN

def prueba_navegacion():
    rutas = [
        "/", "/catalogo", "/nosotros", "/contactos",
        "/prestamos", "/login", "/registro"
    ]

    for ruta in rutas:
        driver.get(f"http://localhost:4200{ruta}")
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

# EJECUCIÓN
intentar(prueba_login, "PRUEBA 1 - LOGIN")
intentar(prueba_registro, "PRUEBA 2 - REGISTRO")
intentar(prueba_catalogo, "PRUEBA 3 - CATALOGO")
intentar(prueba_libro, "PRUEBA 4 - LIBRO")
intentar(prueba_navegacion, "PRUEBA 5 - NAVEGACION")

print("\nTODAS LAS PRUEBAS COMPLETADAS")

driver.quit()