from playwright.sync_api import sync_playwright
from time import sleep
from dotenv import load_dotenv
import os
load_dotenv()

def test_preencher_formulario():
    """Teste: Preencher um formulário de pesquisa"""
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # 1. Navegar para o Google
        page.goto('https://www.google.com')
        print("✓ Página carregada")
        
        # 2. Localizar e preencher o campo de pesquisa
        # Usar o método get_by_placeholder para encontrar o campo
        campo_busca = page.locator('textarea[title="Pesquisar"]')
        campo_busca.fill("Marcos")
        print("✓ Campo de pesquisa preenchido")
        
        # 3. Aguardar um pouco (opcional)
        sleep(1)
        
        # 4. Pressionar Enter para buscar
        campo_busca.press("Enter")
        print("✓ Pesquisa enviada")
        
        # 5. Aguardar os resultados aparecerem
        page.wait_for_selector('[role="main"]')  # Aguardar a seção de resultados
        sleep(2)
        
        # 6. Verificar se encontramos resultados
        titulo = page.title()
        assert "Playwright Python" in titulo
        print(f"✓ Resultados encontrados: {titulo}")
        
        # 7. Tirar screenshot dos resultados
        page.screenshot(path="screenshot_resultados.png")
        print("✓ Screenshot salvo: screenshot_resultados.png")
        
        browser.close()

if __name__ == "__main__":
    test_preencher_formulario()
    print("\n✅ Teste de formulário passou com sucesso!")
