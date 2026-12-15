from selenium import webdriver
# from seleniumwire import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# from bs4 import BeautifulSoup
from selectolax.parser import HTMLParser
import time

class AvitoParser():
    def __init__(self, url, proxy=0):
        self.urls = {'ALL': lambda x: f"https://www.avito.ru/all/telefony/mobilnye_telefony/apple-ASgBAgICAkS0wA3OqzmwwQ2I_Dc?cd=1&p={x + 1}&s=104"}
        self.options = Options()
        self.options.add_argument("--headless")
        self.options.add_argument("--window-size=1280,720")
        self.options.add_argument('--blink-settings=imagesEnabled=false')
        # self.options.add_experimental_option("prefs", {"profile.managed_default_content_settings.images": 2})
        self.options.page_load_strategy = 'none'
        self.driver = webdriver.Chrome(options=self.options)
        self.parse_type = 1
        print('Page loading...')
        self.URL = url
        self.driver.get(self.urls[url](0))
        print('Page loaded')
        self.wait = WebDriverWait(self.driver, 150)

    def parse(self, html):
        all = []
        tree = HTMLParser(html)

        if self.parse_type == 1:
            ads = tree.css(
                'div[class="iva-item-root-Se7z4 photo-slider-slider-ZccM3 iva-item-list-CLaiS iva-item-redesign-H4ow9 iva-item-responsive-GCo6h items-item-kllqq items-listItem-bhZSL js-catalog-item-enum"]')
            for ad in ads:
                title = ad.css(
                    'h3[class="styles-module-root-s3nJ7 styles-module-root-s4tZ2 styles-module-size_l-j3Csw styles-module-size_l_compensated-trWgn styles-module-size_l-ai2ZG styles-module-ellipsis-A5gkK styles-module-weight_bold-Bh2pN stylesMarningNormal-module-root-_xKyG stylesMarningNormal-module-header-l-GrtnL"]')[
                    0].text()
                link = ad.css('a[class="styles-module-root-m3BML styles-module-root_noVisited-HHF0s"]')[0]
                link = 'https://www.avito.ru' + link.attributes['href'].split('?')[0]
                price = ad.css('meta[itemprop="price"]')[0].attributes['content'] + ' ' + \
                        ad.css('meta[itemprop="priceCurrency"]')[0].attributes['content']
                all.append([title, link, price])

        if all != []:
            return all
        else:
            # print("ERROR PARSING 1", self.parse_type)
            ads = tree.css('div[class="iva-item-root-Se7z4 photo-slider-slider-ZccM3 iva-item-list-CLaiS iva-item-redesign-H4ow9 iva-item-ivaItemRedesign-u3mVt iva-item-responsive-GCo6h items-item-Reit3 items-listItem-rKPls js-catalog-item-enum"]')
            for ad in ads:
                title = ad.css('a[data-marker="item-title"]')[0]
                link = 'https://www.avito.ru' + title.attributes['href'].split('?')[0]
                title = title.text()
                price = ad.css('meta[itemprop="price"]')[0].attributes['content'] + ' ' + ad.css('meta[itemprop="priceCurrency"]')[0].attributes['content']
                all.append([title, link, price])
            self.parse_type = 2

            if all == []:
                # print("ERROR PARSING 2", self.parse_type)
                self.parse_type = 1

            return all

    def get_ads(self, count):
        print("Old data scrapping...")

        all = []

        for i in range(count):
            self.driver.get(self.urls[self.URL](i))
            try:
                self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "items-items-Iy89l")))
            except:
                self.driver.refresh()
                self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "items-items-Iy89l")))
            time.sleep(0.2)
            # self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "index-root-gtkvj")))
            # time.sleep(10000)

            all += self.parse(self.driver.page_source)


            # items = self.driver.find_elements(By.CSS_SELECTOR, 'div[data-marker="item"]')
            # for item in items:
            #     title_element = item.find_element(By.CSS_SELECTOR, 'h3[itemprop="name"]')
            #     title = title_element.text.strip()
            #
            #     price = item.find_element(By.CSS_SELECTOR, 'meta[itemprop="price"]')
            #     price = price.get_attribute('content')
            #
            #     link_element = item.find_element(By.CSS_SELECTOR, 'a[itemprop="url"]')
            #     link = link_element.get_attribute('href').strip()
            #
            #     all.append([title, link, price.replace(' ', '') + ' RUB'])

        print("Old data scrapped")

        return [i[1] for i in all][::-1]

    def get_adsU(self):
        all = []
        htmls = []
        self.driver.switch_to.window(self.driver.window_handles[0])
        self.driver.refresh()
        self.driver.switch_to.window(self.driver.window_handles[1])
        self.driver.refresh()
        self.driver.switch_to.window(self.driver.window_handles[0])
        try:
            self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[class="items-items-Iy89l"]')))
        except:
            self.driver.refresh()
            self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[class="items-items-Iy89l"]')))
        htmls.append(self.driver.page_source)
        self.driver.switch_to.window(self.driver.window_handles[1])
        try:
            self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[class="items-items-Iy89l"]')))
        except:
            self.driver.refresh()
            self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[class="items-items-Iy89l"]')))
        htmls.append(self.driver.page_source)
        # driver.close()
        # print(time.time() - t)

        try:
            for html in htmls:
                all += self.parse(html)

            # print(all)
            return all
        except IndexError:
            return self.get_adsU()

    def adaptive_to_U(self):
        print('Page adaptation...')
        self.driver.get(self.urls[self.URL](0))
        self.driver.execute_script(f"window.open('{self.urls[self.URL](1)}');")
        time.sleep(2)
        print('Page adapted')

    def close(self):
        self.driver.quit()


if __name__ == '__main__':
    parser = AvitoParser('ALL', proxy=1)

    # old_data = parser.get_ads(5, True)
    old_data = parser.get_ads(5)
    # print(old_data)
    avgt = []
    parser.adaptive_to_U()
    for i in range(1000):
        t = time.time()

        # data = parser.get_ads(2)
        data = parser.get_adsU()

        data_for_print = []
        if data != old_data:
            for phone in data:
                if phone not in old_data:
                    data_for_print.append(phone)
        old_data += data_for_print.copy()
        # if len(old_data) > 500:
        #     old_data = old_data[:500]
        if data_for_print != []:
            print(*data_for_print, sep='\n')
            # st = '\n'.join([str(x) for x in data_for_print])
            # with open('log.txt', 'a') as f:
            #     f.write(st + '\n')
        else:
            print('No new ads')
            # with open('log.txt', 'a') as f:
            #     f.write(f'No new ads\n')

        # st = '------------------------------------\n'
        # st += f'Progress: {i + 1}/1000\n'
        # avgt.append(time.time() - t)
        # st += f'Time to pars: {round(time.time() - t, 3)} sec\n'
        # st += f'Time avg: {round(sum(avgt) / len(avgt), 3)} sec\n'
        # st += '------------------------------------\n'
        # with open('log.txt', 'a') as f:
        #     f.write(st)
        print('------------------------------------')
        print('Progress:', f'{i + 1}/1000')
        avgt.append(time.time() - t)
        print('Time to pars:', round(time.time() - t, 3), 'sec')
        print('Time avg:', f'{round(sum(avgt) / len(avgt), 3)}', 'sec')
        print('Old data len:', len(old_data))
        print('------------------------------------')


    parser.close()