from openai import OpenAI

client = OpenAI(
    api_key="sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv",  # 此处传token，不带Bearer
    base_url="https://chat.intern-ai.org.cn/api/v1/",
)

chat_rsp = client.chat.completions.create(
    model="intern-latest",
    messages=[{"role": "user", "content": "介绍一下自己"}],
    stream=True,
)

for chunk in chat_rsp:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end='', flush=True)

print()