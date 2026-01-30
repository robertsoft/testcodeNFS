"""
Script de preparação do pacote `teste_login`.

Cria uma cópia seletiva do diretório `teste_login` e (opcionalmente) `.venv` e `.github`
para a pasta de destino, e gera um arquivo zip pronto para compartilhar.

Uso:
    python prepare_package.py --dest ./dist/teste_login_package

"""
import argparse
import os
import shutil
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC_TEST_DIR = os.path.join(ROOT, 'teste_login')


def copy_if_exists(src, dst):
    if os.path.exists(src):
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)
        else:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)


def make_package(dest, include_venv=False):
    dest = os.path.abspath(dest)
    if os.path.exists(dest):
        shutil.rmtree(dest)
    os.makedirs(dest, exist_ok=True)

    # copy teste_login
    if not os.path.exists(SRC_TEST_DIR):
        raise SystemExit('Fonte teste_login não encontrada: ' + SRC_TEST_DIR)
    shutil.copytree(SRC_TEST_DIR, os.path.join(dest, 'teste_login'))

    # optionally copy .venv (only if explicitly requested) and .github if present
    venv_src = os.path.join(ROOT, '.venv')
    github_src = os.path.join(ROOT, '.github')
    if include_venv and os.path.exists(venv_src):
        print('Including .venv in package (this may make the package large)')
        copy_if_exists(venv_src, os.path.join(dest, '.venv'))
    if os.path.exists(github_src):
        copy_if_exists(github_src, os.path.join(dest, '.github'))

    # add a minimal requirements.txt (if workspace has one, copy it)
    req_src = os.path.join(ROOT, 'requirements.txt')
    copy_if_exists(req_src, os.path.join(dest, 'requirements.txt'))

    # create zip
    zip_path = dest + '.zip'
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(dest):
            for f in files:
                full = os.path.join(root, f)
                rel = os.path.relpath(full, os.path.dirname(dest))
                zf.write(full, rel)
    print('Package created at', dest)
    print('Zip created at', zip_path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--dest', '-d', required=True, help='Destino do pacote (diretório)')
    p.add_argument('--include-venv', action='store_true', help='Incluir .venv no pacote (pode ser muito grande)')
    args = p.parse_args()
    make_package(args.dest, include_venv=args.include_venv)


if __name__ == '__main__':
    main()
