# !/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================
@Time : 2024/02/11 10:58
@Author : Nelson
@File : mytop.py
============================
"""
import requests
import re
import json

def get_top_page(url):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'}
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.text
    return None

def parse_page_html(html):
    pattern = re.compile('<dd>.*?board-index.*?>(.*?)</i>.*?data-src="(.*?)".*?name.*?a.*?>(.*?)</a>.*?star.*?>(.*?)</p>.*?releasetime.*?>(.*?)</p>.*?integer.*?>(.*?)</i>.*?fraction.*?>(.*?)</i>.*?</dd>',re.S)
    items = re.findall(pattern, html)
    for item in items:
        yield {'index':item[0],
               'image':item[1],
               'title':item[2],
               'actor':item[3].strip()[3:] if len(item[3]) > 3 else '',
               'time':item[4].strip()[5:] if len(item[4]) > 5 else '',
               'score':item[5]+item[6]}

def save_to_file(content):
    with open('toplist.txt','a',encoding='utf-8') as f:
        f.write(json.dumps(content) + '\n')

def main():
    url = 'https://www.maoyan.com/board/4'
    html = get_top_page(url)
    for item in parse_page_html(html):
        save_to_file(item)

if __name__ == '__main__':
    main()
