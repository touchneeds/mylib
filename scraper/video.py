import requests
from urllib.parse import urljoin

headers = {
    "User-Agent": "Mozilla/5.0"
}

#设置代理
proxies = {
    "http": "http://127.0.0.1:7890",
    "https": "http://127.0.0.1:7890"
}

master_url = "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"

# Step 1：获取 master m3u8
res = requests.get(master_url, headers=headers,proxies=proxies) #获取播放片段索引列表
res.raise_for_status()

lines = res.text.split("\n")

# Step 2：找到子 m3u8（自动）
sub_m3u8 = None
for line in lines:
    if line and not line.startswith("#"):
        sub_m3u8 = urljoin(master_url, line)
        break

print("子 m3u8:", sub_m3u8)

# Step 3：请求子 m3u8
res = requests.get(sub_m3u8, headers=headers)
res.raise_for_status()

lines = res.text.split("\n")

# Step 4：提取 ts
ts_urls = []
for line in lines:
    if line and not line.startswith("#"):
        ts_urls.append(urljoin(sub_m3u8, line))

print(f"共 {len(ts_urls)} 个分片")

# Step 5：下载
with open("output.ts", "wb") as f:
    for i, url in enumerate(ts_urls):
        print(f"下载 {i+1}/{len(ts_urls)}")
        r = requests.get(url, headers=headers)
        f.write(r.content)

print("完成")
