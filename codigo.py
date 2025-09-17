import pyautogui
import time


# Passo 1: Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.PAUSE = 0.5
# abrir o chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# digitar site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

#esperar 3 segundos 
time.sleep(3)

# Passo 2: Fazer login com o usuário e senha fornecidos
pyautogui.click(x=741, y=410) # clicar no campo usuario (o local pode variar)
pyautogui.write("patriotawendell@gmail.com") # escrever o usuario
pyautogui.press("tab") # ir para o campo senha
pyautogui.write("hashtag@123") # escrever a senha
pyautogui.press("enter") # apertar enter para logar

time.sleep(3) # esperar 3 segundos para carregar a proxima pagina

# Passo 3: Importqar a base de dados com os produtos
import pandas as pd # importar a biblioteca pandas
tabela = pd.read_csv("produtos.csv") # ler a tabela produtos.csv
print(tabela) # mostrar a tabela

# Passo 4: Cadastrar um produto
pyautogui.click(x=707, y=292) # clicar no botao novo produto (o local pode variar)

codigo = "MOLO000251"
pyautogui.write(codigo) # escrever o codigo
pyautogui.press("tab") # ir para o campo descricao

marca = "Logitech"
pyautogui.write(marca) # escrever a marca
pyautogui.press("tab") # ir para o campo tipo

tipo =  "Mouse"
pyautogui.write(tipo) # escrever o tipo
pyautogui.press("tab") # ir para o campo categoria

categoria = "1"
pyautogui.write(categoria) # escrever a categoria
pyautogui.press("tab") # ir para o campo preco unitario

preco_unitario = "25.95"
pyautogui.write(preco_unitario) # escrever o preco unitario
pyautogui.press("tab") # ir para o campo preco de custo

custo = "6.50"
pyautogui.write(custo) # escrever o preco de custo
pyautogui.press("tab") # ir para o campo quantidade em estoque

obs = ""
pyautogui.write(obs) # escrever a observacao
pyautogui.press("tab") # ir para o botao salvar
pyautogui.press("enter") # apertar enter para salvar
time.sleep(2) # esperar 2 segundos para salvar

pyautogui.scroll(10000) # subir a tela

# Passo 5: Repetir para todos os produtos
for linha in tabela.index: # para cada linha na tabela
    pyautogui.click(x=707, y=292) # clicar no botao novo produto (o local pode variar)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo) # escrever o codigo
    pyautogui.press("tab") # ir para o campo descricao

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca) # escrever a marca
    pyautogui.press("tab") # ir para o campo tipo

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo) # escrever o tipo
    pyautogui.press("tab") # ir para o campo categoria

    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write(str(categoria)) # escrever a categoria
    pyautogui.press("tab") # ir para o campo preco unitario
    
    preco_unitario = tabela.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco_unitario)) # escrever o preco unitario
    pyautogui.press("tab") # ir para o campo preco de custo

    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo)) # escrever o preco de custo
    pyautogui.press("tab") # ir para o campo quantidade em estoque

    obs = tabela.loc[linha, "obs"]
    pyautogui.write(str(obs)) # escrever a observacao
    pyautogui.press("tab") # ir para o botao salvar
    pyautogui.press("enter") # apertar enter para salvar
    time.sleep(2) # esperar 2 segundos para salvar
    pyautogui.scroll(10000) # subir a tela
# Passo 6: Fechar o sistema
pyautogui.click(x=1899, y=24) # clicar no X para fechar o chrome (o local pode variar)
# pyautogui.hotkey("alt", "f4") # apertar alt + f4 para fechar o chrome




   