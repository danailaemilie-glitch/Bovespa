#https://maisretorno.com/indice/ibov
import requests
import bs4
from bs4 import BeautifulSoup
import pandas

print ('Request: ')
response = requests.get('https://maisretorno.com/indice/ibov')
print (response.text[:600])

print ('BeautifulSoup: ')
soup = bs4.BeautifulSoup(response.text,'html.parser')
print (soup.prettify()[:1000])


print ('Pandas: ')
url_dados = pandas.read_html('https://maisretorno.com/indice/ibov')
print (url_dados)