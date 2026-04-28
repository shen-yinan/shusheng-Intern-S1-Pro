import requests
import json

url = 'https://chat.intern-ai.org.cn/api/v1/chat/completions'
header = {
    'Content-Type':'application/json',
    "Authorization":"Bearer sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv"
}
data = {
    "model": "intern-s1-pro",   #多模态模型

    "messages": [
        {
            "role": "user",
            "content": "你好"
        },
        {
            "role": "assistant",
            "content": "你好，我是 internvl"
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "请描述图片内容"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://ts3.tc.mm.bing.net/th/id/OIP-C.5jVuxYbcen0BfpUtfHTizQHaE8?rs=1&pid=ImgDetMain&o=7&rm=3"  #网络图片
                    }
                },
            ]
        }
    ],
    "stream": True,
}

response = requests.post(url, headers=header,data=json.dumps(data), stream=True)

'''
# ========== 调试信息 ==========
print("=" * 50)
print("【调试信息】")
print("=" * 50)
print(f"状态码: {response.status_code}")
print(f"状态说明: {response.reason}")
print("=" * 50)
print("【响应头】")
print("=" * 50)
for key, value in response.headers.items():
    print(f"{key}: {value}")
print("=" * 50)
print("【响应内容】")
print("=" * 50)

# 读取响应内容
if response.status_code == 200:
    # 成功时，逐行读取流式数据
    for line in response.iter_lines():
        if line:
            print(line.decode('utf-8'))
else:
    # 失败时，打印错误详情
    print(response.text)
print("=" * 50)
'''

for line in response.iter_lines():
    if line:
        # 去掉 "data: " 前缀
        line_str = line.decode('utf-8')
        if line_str.startswith('data: '):
            line_str = line_str[6:]  # 去掉 "data: "

        # 跳过 [DONE] 标记
        if line_str == '[DONE]':
            break

        try:
            # 解析JSON
            chunk = json.loads(line_str)
            # 提取内容
            content = chunk['choices'][0]['delta'].get('content', '')
            if content:
                print(content, end='', flush=True)  # 不换行，实时打印
        except:
            pass

print()  # 最后换行