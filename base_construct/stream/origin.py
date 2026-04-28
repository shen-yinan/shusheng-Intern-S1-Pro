import requests
import json

url = 'https://chat.intern-ai.org.cn/api/v1/chat/completions'
header = {
    'Content-Type':'application/json',
    "Authorization":"sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv"
}
data = {
    "model": "intern-latest",
    "messages": [{
        "role": "user",
        "content": "介绍一下自己"
    }],
    "stream": True,
}

response = requests.post(url, headers=header,data=json.dumps(data), stream=True)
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