import requests
import pandas as pd
import save_csv as sc
from bs4 import BeautifulSoup

x = requests.get('https://quotes.toscrape.com/')
print(x.status_code)

soup = BeautifulSoup(x.text, 'html.parser')

data_list = []
#Take data from web
for i in soup.find_all('div', class_='quote'):
    Txt = i.find('span', class_='text')
    Author = i.find('small', class_='author')

    Quote = {
        "Author": Author.text,
        "Quote": Txt.text
    }

    data_list.append(Quote)

    print("Quote added! - " + str(Quote))

data = pd.DataFrame(data_list)

sc.save_to_csv(data)
    

#for link in soup.find_all('a'):
#    print(link.get('href'))

