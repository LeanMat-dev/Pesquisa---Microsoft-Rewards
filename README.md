# Pesquisa Microsoft Rewards

Script Python que abre o Microsoft Edge com Playwright e executa uma lista de pesquisas no Bing.

## Requisitos

- Windows com Microsoft Edge instalado
- Python 3
- Perfil local do Edge que será copiado na primeira execução

## Instalação

Clone o repositório e instale as dependências:

```powershell
git clone https://github.com/LeanMat-dev/Pesquisa---Microsoft-Rewards.git
cd Pesquisa---Microsoft-Rewards
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Configuração

Por padrão, o script procura o perfil do Edge em `%LOCALAPPDATA%\Microsoft\Edge\User Data` e usa o perfil `Default`. Na primeira execução, copia esse perfil para `%LOCALAPPDATA%\Playwright\Edge User Data`.

Se o Edge ou o perfil estiver em outro local, configure estas variáveis no PowerShell antes de iniciar o script:

```powershell
$env:EDGE_USER_DATA_DIR = "D:\Caminho\para\Edge\User Data"
$env:PLAYWRIGHT_EDGE_USER_DATA_DIR = "D:\Caminho\para\Playwright\Edge User Data"
$env:EDGE_PROFILE = "Default"
```

- `EDGE_USER_DATA_DIR`: pasta de dados original do Edge.
- `PLAYWRIGHT_EDGE_USER_DATA_DIR`: pasta onde o Playwright mantém a cópia do perfil.
- `EDGE_PROFILE`: nome da pasta do perfil, por exemplo `Default` ou `Profile 1`.

O perfil é copiado apenas na primeira execução. Se você mudar o perfil ou a pasta de origem depois, apague a cópia de destino para que o script a crie novamente.

## Executar

Na pasta do projeto, rode:

```powershell
.\.venv\Scripts\python.exe "Pesquisar - Edge.py"
```

As pesquisas são definidas na lista `PALAVRAS` do arquivo `Pesquisar - Edge.py`. Ao final, pressione Enter para fechar o Edge.

## Dados locais

O script copia dados do perfil do Edge, que podem incluir informações de sessão. A cópia padrão fica fora do repositório, em `%LOCALAPPDATA%\Playwright\Edge User Data`; não envie essa pasta ao GitHub.