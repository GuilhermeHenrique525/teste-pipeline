import pytest
import time
from selenium import webdriver

chrome_path = rf"C:\Users\henri\OneDrive\Projetos\chrome-win64\chrome-win64\chrome.exe"

chrome_options = webdriver.ChromeOptions()
chrome_options.binary_location = chrome_path
driver = webdriver.Chrome(options=chrome_options)

url = "https://www.youtube.com/"

#teste da pagina inicial
driver.get(url)
time.sleep(5)
assert "youtube" in driver.title.lower()
assert "Pesquisar" in driver.page_source
print("Teste da pagina inicial com sucesso!")

driver.get(url + "/feed/subscriptions")
time.sleep(5)
print("Teste da inscrição com sucesso")

# No arquivo de testes (test_user_management.py)
import pytest


#Fazer test de login
#@pytest.fixture
#def new_user_data():
#    return {
#        'username': 'novousuario',
#        'email': 'novousuario@example.com',
#        'password': 'senha123'
#    }
#
#def test_register_new_user(new_user_data):
#    # Simula o cadastro de um novo usuário
#    result = register_user(new_user_data)
    # Verifica se o usuário foi adicionado corretamente ao sistema
#    assert result == 'Usuário cadastrado com sucesso'

# Função que simula o cadastro de um novo usuário
#def register_user(user_data):
#    # Lógica para cadastrar o usuário...
#    return 'Usuário cadastrado com sucesso'