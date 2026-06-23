import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL_LOGIN = "https://app.draservsul.com.br/auth/login"
URL_ADMISSAO = "https://app.draservsul.com.br/operacional/admissao/listar"
URL_COLABORADOR = "https://app.draservsul.com.br/operacional/colaborador/listar"

USER = input("Usuário: ")
PASSWORD = input("Senha: ")
FILE = "ADMITIDOS.txt"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 30)

# =========================
# LOGIN
# =========================

driver.get(URL_LOGIN)

wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//input[@type='text']")
    )
).send_keys(USER)

wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//input[@type='password']")
    )
).send_keys(PASSWORD + Keys.ENTER)

time.sleep(5)


# =========================
# FUNÇÃO DE BUSCA + DOWNLOAD
# =========================

def processar_matricula(mat, url):
    driver.get(url)

    search = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//input[contains(@placeholder,'Buscar')]")
        )
    )

    search.click()
    search.send_keys(Keys.CONTROL + "a")
    search.send_keys(Keys.DELETE)
    search.send_keys(mat)
    search.send_keys(Keys.ENTER)

    driver.execute_script("""
        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
        arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
    """, search)

    time.sleep(4)

    # =========================
    # PEGAR A LINHA EXATA DA MATRÍCULA
    # =========================

    linha = driver.find_elements(
        By.XPATH,
        f"//table//tr[.//*[contains(text(),'{mat}-') or contains(text(),'{mat} -')]]"
    )

    if len(linha) == 0:
        return False

    linha = linha[0]

    # botão do olho SOMENTE da linha correta
    eye = linha.find_element(
        By.XPATH,
        ".//td[last()]//button"
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        eye
    )

    time.sleep(1)
    driver.execute_script("arguments[0].click();", eye)
    time.sleep(3)

    # =========================
    # UNIFORMES
    # =========================

    uni = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Uniformes')]")
        )
    )

    driver.execute_script("arguments[0].click();", uni)

    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//*[contains(text(),'Observação Uniforme')]")
        )
    )

    time.sleep(2)

    # =========================
    # EXPORTAR FICHA EPI
    # =========================

    exp = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Exportar Ficha EPI')]")
        )
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        exp
    )

    time.sleep(1)
    driver.execute_script("arguments[0].click();", exp)

    time.sleep(5)
    return True


# =========================
# LER MATRÍCULAS
# =========================

with open(FILE, "r", encoding="utf-8") as f:
    matriculas = [x.strip() for x in f if x.strip()]


# =========================
# LOOP PRINCIPAL
# =========================

for mat in matriculas:
    print(f"🔎 Processando: {mat}")

    try:
        # tenta primeiro em Admissão
        ok = processar_matricula(mat, URL_ADMISSAO)

        if ok:
            print(f"✅ Exportado (Admissão): {mat}")
            continue

        print("↪ Não encontrado em Admissão, tentando Colaborador...")

        # tenta depois em Colaborador
        ok = processar_matricula(mat, URL_COLABORADOR)

        if ok:
            print(f"✅ Exportado (Colaborador): {mat}")
        else:
            print(f"❌ Não encontrado: {mat}")

    except Exception as e:
        print(f"❌ Erro em {mat}: {e}")

print("🏁 FINALIZADO")
driver.quit()
