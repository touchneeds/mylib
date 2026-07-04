import requests
import os
from bs4 import BeautifulSoup
from urllib.parse import quote
# ✅ 搜索关键词
keyword = "hk"
num = 10
# URL 编码，处理空格和特殊字符
encoded_keyword = quote(keyword)
url = f"https://search.bilibili.com/all?keyword={encoded_keyword}&search_source=1"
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

    pic = soup.select(".bili-video-card .bili-video-card__cover")
    
    for i, card in enumerate(pic[:num]):
        img_src = 'https:' + card.find("img").get('src')
        print(i+1, img_src)
        filename = folder + f"{i}.jpg"
        os.makedirs(folder, exist_ok=True)
        try:
            resp = requests.get(img_src, headers=headers, timeout=10)
            resp.raise_for_status()
            with open(filename, "wb") as f:
                f.write(resp.content)
            print(f"保存图片: {filename}")
        except:
            pass

except requests.exceptions.RequestException as e:
    print("请求失败:", e)
