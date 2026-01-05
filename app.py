# This app Scrap product data from amazon website

# BeatuifulSoup4
# requests
#lxml


from bs4 import BeautifulSoup
import requests
import csv

url = "https://www.amazon.in/Noise-Launched-Wireless-Over-Ear-Headphones/dp/B0DGV6TB8D/ref=sr_1_1_sspa?crid=GU3YY1QDPVX&dib=eyJ2IjoiMSJ9.vTiDSUsNtySoX1bm_sYAlPuSwVUx3rYMHomdIZohwu4cW9swC_q4uQ8Z38g36PBwpNOmJKUmY0iEsG7AShPe5Ik-WLuu3n6cmILS67WrO2rmkoFnNtDpQ74g1feHSqRZVQ4PxiirMBG8mYPu-KD_fdbwdf8FkGEGUY3ylaSmipDRs2LZVjWO3uW6HAJ74bpCuF9ZGLcsLotMcbZtc3mp0PClREKTsDQcrYKLTjABz8k.o9V-YF-z9fIshabBt584AGlxaK5zRI47aewM8QAG2ac&dib_tag=se&keywords=apple%2Bairpods%2Bpro%2Bmax&nsdOptOutParam=true&qid=1767079499&sprefix=apple%2Bairpods%2Bpro%2Bma%2Caps%2C420&sr=8-1-spons&aref=lWCDe68Ep4&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    #print(response.status_code)
    html_content = response.text

else:
    print("Fetching error:", response.status_code)


soup = BeautifulSoup(html_content, 'lxml')

#print(soup.prettify())

product_title = soup.find("span", id='productTitle').text.strip()
product_price = soup.find("span", class_='a-price-whole').text.strip()
product_rating = soup.find("span",id="acrPopover").text.strip()
product_bp = soup.find("ul", class_="a-unordered-list a-vertical a-spacing-mini").text.strip()
product_review = soup.find("ul", id="cm-cr-dp-review-list").text.strip()


print("Product Title:", product_title)
print("Product Price: ₹", product_price)
print("Product Rating:", product_rating)
print("Product Best Price: ₹", product_bp)
print("Product Reviews:", product_review)

with open('amazon_product_data.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Product Title', 'Product Price', 'Product Rating', 'Product Best Price', 'Product Reviews'])
    writer.writerow([product_title, product_price, product_rating, product_bp, product_review])

print("Product data save ")