from playwright.sync_api import sync_playwright
from time import sleep
from dotenv import load_dotenv
import os
load_dotenv()

def test_preencher_formulario():
    user=os.getenv("user")
    password=os.getenv("password")
    """Teste: Preencher um formulário de pesquisa"""
            
    with sync_playwright() as p:
        print(f"Usuário: {user}, Senha: {password}")
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # 1. Navegar para o Google
        page.goto('https://portaldoaluno.grupoceuma.com.br/FrameHTML/web/app/edu/portaleducacional/login/')
        print("✓ Página carregada")
        
        # 2. Localizar e preencher o campo de pesquisa
        # Usar o método get_by_placeholder para encontrar o campo
        page.wait_for_load_state("networkidle")
        campo_busca = page.locator('input[id="User"]')
        campo_busca.fill(user)
        print("✓ Campo de usuario preenchido")
        campo_senha = page.locator('input[id="Pass"]')
        campo_senha.fill(password)
        print("✓ Campo de senha preenchido")
        page.locator('input[value="Acessar"]').click()
        
        # 3. Aguardar um pouco (opcional)
        page.wait_for_load_state("networkidle")
        page.locator('span[title="Grade Curricular"]').click()
        sleep(2)
        page.wait_for_load_state("networkidle")
        page.locator('#todos div[title="1º PERÍODO"]').click()
        sleep(5)
        
        # 4. Tirar screenshot dos resultados
        page.screenshot(path="screenshot_resultados.png")
        print("✓ Screenshot salvo: screenshot_resultados.png")
        
        browser.close()

if __name__ == "__main__":
    test_preencher_formulario()
    print("\n✅ Teste de formulário passou com sucesso!")
