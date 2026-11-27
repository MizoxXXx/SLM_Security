import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        data = json.load(f)
    return data

# 获取JSON对应的Python对象
data = readJSON('https://api.douban.com/v2/book/2129650')
print(data)
print(type(data))

# 打印出JSON的任意层结构
print(data['title'])
print(data['rating']['max'])

# 利用dict来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)
print(type(info))

# 利用list来存储JSON数据
data = readJSON('https://api.douban.com/v2/book/2129650')
info = data['rating']['max']
print(info)