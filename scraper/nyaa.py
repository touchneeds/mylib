import requests
import os
from bs4 import BeautifulSoup
from urllib.parse import quote
# ✅ 搜索关键词
keyword = "fate strange fake 13"
match_words = ['']
num = 100
page = 2
# URL 编码，处理空格和特殊字符
encoded_keyword = quote(keyword)
url = f"https://nyaa.si/?f=0&c=0_0&q={encoded_keyword}"
folder = f'./download/{keyword}/'
# 构建搜索 URL
headers = {
    "User-Agent": "Mozilla/5.0"
}

#设置代理
proxies = {
    "http": "http://127.0.0.1:7890",
    "https": "http://127.0.0.1:7890"
}

def get_links(url=url,match_words =match_words,num = num):
    titles = []
    links = []
    print('',file=open('temp.txt','w', encoding="utf-8"))
    for p in range(page):
        url = f"https://nyaa.si/?f=0&c=0_0&q={encoded_keyword}" + f"&p={p}"
        try:
            response = requests.get(
                url,
                headers=headers,
                proxies=proxies,
                timeout=10
            )
            response.raise_for_status()  # 检查是否请求成功
            #解析html
            soup = BeautifulSoup(response.text, "html.parser")
            tds = soup.select("table tbody tr")

            for i, td in enumerate(tds[:num]):
                title = td.select_one('td:nth-child(2)').text
                link = 'https://nyaa.si' + td.select_one('td:nth-child(3) a')['href']
                if all(k in title for k in match_words):
                    titles.append(title)
                    links.append(link)
                    print(f'page{p+1}',i+1, title, link,file=open('temp.txt','a', encoding="utf-8"))

        except requests.exceptions.RequestException as e:
            print("请求失败:", e)

    return titles,links

        # filename = folder + f"{img_src}"
        # os.makedirs(folder, exist_ok=True)
        # try:
        #     resp = requests.get(img_src, headers=headers, timeout=10)
        #     resp.raise_for_status()
        #     with open(filename, "wb") as f:
        #         f.write(resp.content)
        #     print(f"保存图片: {filename}")
        # except:
        #     pass
        
get_links(url=url)

