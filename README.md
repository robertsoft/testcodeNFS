# teste_login Package

Este repositório contém a suíte de testes automatizados extraída do workspace principal.

Conteúdo incluído:
- `teste_login/` (scripts, testes, `.session` diagnostics)
- opcionalmente `.venv/` e `.github/` (se presentes no workspace original)

Como empacotar e usar

1. Gere o pacote com o script `prepare_package.py` (executar a partir da raiz do workspace):

```bash
python3 teste_login_package/prepare_package.py --dest ./dist/teste_login_package
```

2. Entre em `dist/teste_login_package` e instale dependências (recomendo criar um venv):

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Rode o script principal para capturar/rodar o entrypoint (exemplo):

```bash
python teste_login/scripts/capture_editor_run_click.py --input ../COMGAS/CM-6134/entrypoint_geo.php
```

Obs:
- As credenciais padrão são lidas de `teste_login/tests/vars.robot` ou via variáveis de ambiente `SIMOVA_USERNAME` / `SIMOVA_PASSWORD`.
- Logs e artefatos são gravados em `teste_login/.session/`.

Licença: (mantenha a mesma do seu projeto principal)
# Pacote de distribuição: teste_login

Esta pasta contém uma cópia minimal do script de captura e instruções para a equipe clonar/usar sem trazer todo o repositório.

Conteúdo:
- `capture_editor_run_click.py`: script Selenium pronto para uso (mesma versão presente em `teste_login/scripts`).
- `README.md`: este arquivo com instruções básicas.

**Detalhes de execução**

Para instruções detalhadas sobre como informar usuário/senha, sobrescrever o domínio ou apontar o arquivo PHP a ser executado (ex.: `COMGAS/CM-6134/entrypoint_geo.php`), veja o documento dedicado:

- `teste_login/EXECUCAO_ENTRYPOINT.md` — contém exemplos práticos de uso, instruções de variáveis de ambiente (`SIMOVA_USERNAME`, `SIMOVA_PASSWORD`), opções do Robot Framework e onde encontrar os artefatos gerados.

Como usar (mínimo):

1. Clonar este repositório/pasta em um workspace.
2. Criar um virtualenv e instalar `selenium`.

```bash
python -m venv .venv
source .venv/bin/activate  # ou .venv\Scripts\Activate.ps1 no Windows
pip install selenium
```

3. Colocar em `./.session/` os arquivos de sessão (`selenium_cookies.json` e `selenium_localstorage.json`) ou fornecer credenciais via variáveis de ambiente `SIMOVA_USERNAME`/`SIMOVA_PASSWORD`.

4. Executar:

```bash
python capture_editor_run_click.py --input "path/to/entrypoint_geo.php"
```

Os artefatos são gravados em `./.session/` e o `result_test_<inputbasename>.txt` será colocado ao lado do arquivo de entrada.
