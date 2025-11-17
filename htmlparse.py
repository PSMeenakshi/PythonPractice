import bs4, requests

def getUdemyPrice(productUrl):
    res = requests.get(productUrl)
    res.raise_for_status()
    soup = bs4.BeautifulSoup(res.text,'html.parser')
    elems = soup.select('#u274-tabs--235-content-0 > div:nth-child(2) > div.generic-purchase-section--main-cta-container--LGsJD > div.generic-purchase-section--buy-box-main--W9rN0 > div > div:nth-child(2) > div > div > div > span:nth-child(2) > span')
    return elems[0].text.strip()

price = getUdemyPrice('https://www.udemy.com/course/data-analysis-with-pandas/?couponCode=KEEPLEARNING')
print('The price is '+ price)
