import requests
url='https://books.toscrape.com'
response=requests.get(url)
from bs4 import BeautifulSoup
soup=BeautifulSoup(response.text,'html.parser')
data=[]
for p in soup.find_all("article",class_="product_pod"):
  data.append({  'name':p.find('h3').find('a')['title'].strip(),
                 'price': p.find('p',class_='price_color').text.strip()})
import csv
with open("products.csv", "w", newline="", encoding="utf-8") as f:
   writer=csv.DictWriter(f,fieldnames=['name','price'])
   writer.writeheader()
   writer.writerows(data)
   print(f"Saved {len(data)} rows")  




                                                            
  