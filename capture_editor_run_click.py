#!/usr/bin/env python3
"""
Versão standalone do script de captura (cópia reduzida).
Copie este arquivo para o ambiente da sua equipe e siga o README.
"""
import os
import time
import json
from urllib.parse import urlparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DOMAIN = 'https://comgas.p.simova.com.br'
TEST_PATH = '/admin/entrypoint/test'
SESSION_DIR = os.path.join(os.path.dirname(__file__), '.session')

def load_cookies(path):
    if not os.path.exists(path):
        return []
    try:
        return json.load(open(path, 'r', encoding='utf-8'))
    except Exception:
        return []

def main():
    inp = os.environ.get('INPUT_FILE') or ''
    if not inp:
        print('Set INPUT_FILE env var to path of entrypoint file')
        return
    code = open(inp, 'r', encoding='utf-8').read()
    options = webdriver.ChromeOptions()
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    try:
        driver.get(DOMAIN)
        time.sleep(0.5)
        # try to restore cookies
        ck = load_cookies(os.path.join(SESSION_DIR, 'selenium_cookies.json'))
        for c in ck:
            try:
                driver.add_cookie({'name': c.get('name'), 'value': c.get('value')})
            except Exception:
                pass
        driver.get(DOMAIN + TEST_PATH)
        time.sleep(1)
        # simple injection
        try:
            driver.execute_script("var cm=document.querySelector('.CodeMirror'); if(cm&&cm.CodeMirror){cm.CodeMirror.setValue(arguments[0]);}", code)
        except Exception:
            pass
        try:
            btn = WebDriverWait(driver, 5).until(lambda d: d.find_element(By.XPATH, "//button[contains(translate(@title,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'executar')]") )
            btn.click()
        except Exception:
            pass
        time.sleep(2)
        try:
            out = driver.find_element(By.ID, 'editor__output').text
        except Exception:
            out = ''
        with open(os.path.join(os.path.dirname(inp), 'result_test_'+os.path.splitext(os.path.basename(inp))[0]+'.txt'), 'w', encoding='utf-8') as f:
            f.write(out)
        print('Wrote output')
    finally:
        driver.quit()

if __name__ == '__main__':
    main()
