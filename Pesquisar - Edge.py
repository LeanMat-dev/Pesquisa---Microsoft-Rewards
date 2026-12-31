import os
import random
import shutil
from pathlib import Path
from time import sleep
from playwright.sync_api import sync_playwright

# Usa os dados locais do usuário atual por padrão no Windows.
# Defina estas variáveis de ambiente se o perfil do Edge estiver em outro local.
LOCAL_APP_DATA = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
ORIGEM = Path(
    os.environ.get(
        "EDGE_USER_DATA_DIR",
        LOCAL_APP_DATA / "Microsoft" / "Edge" / "User Data",
    )
)
DESTINO = Path(
    os.environ.get(
        "PLAYWRIGHT_EDGE_USER_DATA_DIR",
        LOCAL_APP_DATA / "Playwright" / "Edge User Data",
    )
)
PERFIL = os.environ.get("EDGE_PROFILE", "Default")

# Copia o perfil só se ainda não foi copiado
if not (DESTINO / PERFIL).exists():
    DESTINO.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ORIGEM / "Local State", DESTINO / "Local State")
    shutil.copytree(
        ORIGEM / PERFIL,
        DESTINO / PERFIL,
        ignore=shutil.ignore_patterns(
            "Cache", "Code Cache", "GPUCache", "Service Worker", "Singleton*", "*.lock"
        ),
    )

PALAVRAS = [
    "tecnologia", "viagem", "receita", "futebol", "música",
    "filme", "livro", "clima", "história", "ciência",
    "jogo", "carro", "saúde", "moda", "fotografia",
    "economia", "cinema", "culinária", "esporte", "natureza", "serie a", "serie b"
]

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=str(DESTINO),
        channel="msedge",
        headless=False,
        args=[f"--profile-directory={PERFIL}", "--new-window"],
    )

    page = context.new_page()
    page.goto("https://www.bing.com/?cc=br")

    for palavra in PALAVRAS:
        caixa = page.locator("#sb_form_q")      # o textarea, não o form
        caixa.click()
        caixa.fill("")                          # garante campo vazio
        caixa.press_sequentially(palavra, delay=random.randint(60, 140))
        page.keyboard.press("Enter")

        page.wait_for_selector("#b_results")    # espera a página de resultados
        page.wait_for_load_state("load")

        page.mouse.move(400, 400)
        page.mouse.wheel(0, 1000)                # rola sem depender do contexto JS
        sleep(10)

    input("Enter para fechar...")
    context.close()
