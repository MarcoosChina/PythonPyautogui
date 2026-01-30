# Passo 1: entrar no sistema da empresa
# Passo 2 fazer login
# Passo 3: importar base de dados
# Passo 4: cadastrar um produto
# Passo 5: repetir para todos os produtos

import pyautogui as pg
import pandas as pd
import time

# pyautogui.click -> clica em algum luguar
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta uma combinação de teclas

#cada ação demora um tempo de 0.5s para ser executada
pg.PAUSE = 0.5
#irá pressionar a tecla win
pg.press("win")
#irá escrever "chrome e entrar no navegador"
pg.write("chrome")
pg.press("enter")
pg.click(x=501, y=436)
# Passo 1: entrar no sistema da empresa
pg.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pg.press("enter")
#pause de 1s após logar
pg.sleep(1)
#clica no campo email
pg.click(x=502, y=375)
pg.write("pythontest@gmail.com")

#clica no campo senha
pg.click(x=566, y=466)
pg.write("123456")

#clica em LOGAR
# Passo 2 fazer login
pg.click(x=667, y=533)

pg.sleep(1)
# Passo 3: importar base de dados
tabela = pd.read_csv("produtos.csv")
print(tabela)

# Passo 4: cadastrar um produto
for linha in tabela.index:
    pg.click(x=514, y=260)

    codigo = tabela.loc[linha, "codigo"]
    pg.write(codigo)
    pg.press("tab")

    marca = tabela.loc[linha, "marca"]
    pg.write(marca)
    pg.press("tab")

    tipo = tabela.loc[linha, "tipo"]
    tipo = "mouse"
    pg.write(tipo)
    pg.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pg.write(categoria)
    pg.press("tab")

    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pg.write(preco_unitario)
    pg.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pg.write(custo)
    pg.press("tab")

    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":
        pg.write(obs)

    #irá clicar no botão de enviar
    pg.press("tab")
    pg.press("enter")

    pg.scroll(10000)



