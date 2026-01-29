from playwright.sync_api import sync_playwright

def test_abrir_google():
    """Teste simples: abrir o Google e verificar o título"""
    
    # Iniciar o Playwright
    with sync_playwright() as p:
        # Lançar o navegador Chrome
        browser = p.chromium.launch(headless=False)  # headless=False mostra a janela
        
        # Criar uma nova página
        page = browser.new_page()
        
        # Navegar para o Google
        page.goto('https://www.google.com')
        
        # Capturar o título da página
        titulo = page.title()
        print(f"Título da página: {titulo}")
        
        # Verificar se o título contém "Google"
        assert "Google" in titulo, f"Título esperado contém 'Google', mas obtive: {titulo}"
        
        # Fechar o navegador
        browser.close()

if __name__ == "__main__":
    test_abrir_google()
    print("✅ Teste passou com sucesso!")
