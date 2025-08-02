#Requisição para o site
import requests
#Traduzir Resposta
from bs4 import BeautifulSoup


#url Acesso
url = "https://g1.globo.com/"

#Fazendo busca de requisição HTTP
resposta = requests.get(url)

if resposta.status_code == 200:
 #200 -> OK

    #traduzir a resposta
    soup = BeautifulSoup(resposta.text, "html.parser")
    ##print(soup)
    noticias = soup.find_all("a", class_= "feed-post-link")
    print("Ultimas noticias G1:")

    #Percorrendo todas as noticias

    for index,noticia in enumerate(noticias):
        #escrevendo cada noticas
        print(f'{index+1}.{noticia.text}')


else:
    print(resposta)