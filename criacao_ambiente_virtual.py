import os
import subprocess
import sys

def criar_ambiente(diretorio_projeto):
    if not os.path.exists(diretorio_projeto):
        print("O diretorio informado não existe")
        return
    venv_path = os.path.join(diretorio_projeto, 'venv')
    
    if os.path.exists(venv_path):
        print("O ambiente virutal ja existe")
        return
    try:
        subprocess.run([sys.executable, '-m', 'venv', venv_path], check=True)
        print("Ambiente criado com êxito")
    except subprocess.CalledProcessError as e:
        print(f"Deu ruim chefe: {e}")

def instalar_dependencias(diretorio_projeto, requirement_file):
    if not os.path.exists(requirement_file):
        print("O arquivo requirement_file.txt não existe")
        return
    
    if os.name == 'nt': 
        pip_path = os.path.join(diretorio_projeto, 'venv', 'Scripts', 'pip.exe')
    else:              
        pip_path = os.path.join(diretorio_projeto, 'venv', 'bin', 'pip')
    
    try:
        subprocess.run([pip_path, 'install', '-r', requirement_file], check=True)
        print("Deu bom pai baixou tudo")
    except subprocess.CalledProcessError as e:
        print(f"Deu ruim pai: {e}")

def main():
    if len(sys.argv) < 2:
        print("Erro: Você precisa informar o diretório do projeto.")
        print("Exemplo de uso: python seu_script.py C:\\caminho\\para\\projeto")
        return

    diretorio_projeto = sys.argv[1]
    requirement_file = os.path.join(diretorio_projeto, 'requirement_file.txt')
    
    criar_ambiente(diretorio_projeto)
    instalar_dependencias(diretorio_projeto, requirement_file)

if __name__ == "__main__":
    main()
