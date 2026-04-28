import requests
import json

class InternS1Client:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.url = "https://chat.intern-ai.org.cn/api/v1/chat/completions"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"  # 🔥 关键修复：加Bearer前缀！
        }

    def chat(self, prompt: str, stream: bool = False) -> str:
        data = {
            "model": "intern-s1-pro",
            "messages": [{"role": "user", "content": prompt}],
            "stream": stream
        }
        if stream:
            return self._stream_request(data)
        else:
            return self._sync_request(data)

    def chat_with_image(self, prompt: str, image_url: str, stream: bool = False) -> str:
        data = {
            "model": "intern-s1-pro",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": image_url}}
                    ]
                }
            ],
            "stream": stream
        }
        if stream:
            return self._stream_request(data)
        else:
            return self._sync_request(data)

    def _sync_request(self, data) -> str:
        response = requests.post(self.url, headers=self.headers, json=data)
        # 🔥 加错误检查，打印响应详情
        if response.status_code != 200:
            print(f"API请求失败，状态码：{response.status_code}，响应：{response.text}")
            return ""
        result = response.json()
        return result["choices"][0]["message"]["content"]

    def _stream_request(self, data) -> str:
        response = requests.post(self.url, headers=self.headers, json=data, stream=True)
        # 🔥 加错误检查
        if response.status_code != 200:
            print(f"API请求失败，状态码：{response.status_code}，响应：{response.text}")
            return ""
        full_content = ""
        for line in response.iter_lines():
            if not line:
                continue
            line_str = line.decode('utf-8')
            if line_str.startswith('data: '):
                line_str = line_str[6:]
            if line_str == '[DONE]':
                break
            try:
                chunk = json.loads(line_str)
                # 🔥 兼容两种响应格式：content / reasoning_content
                content = chunk['choices'][0]['delta'].get('content', '')
                reasoning = chunk['choices'][0]['delta'].get('reasoning_content', '')
                if reasoning:
                    print(f"【推理过程】{reasoning}", end='', flush=True)
                if content:
                    if not full_content:
                        print("\n【最终回复】", end='', flush=True)
                    print(content, end='', flush=True)
                    full_content += content
            except Exception as e:
                print(f"\n解析错误：{e}，行内容：{line_str}")
                pass
        print()
        return full_content

def main():
    print("=" * 50)
    print("🤖 书生大模型 Intern-S1-Pro 交互式工具")
    print("=" * 50)

    # 替换成B同学给你的真实API Key
    api_key = "sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv"

    client = InternS1Client(api_key)
    print("\n✅ 初始化成功！")
    print("-" * 50)

    print("\n请选择模式：")
    print("1. 纯文本对话")
    print("2. 图片识别对话")
    mode = input("请输入模式: ").strip()

    print("\n请选择输出方式：")
    print("1. 流式输出")
    print("2. 非流式输出")
    stream_choice = input("请输入: ").strip()
    stream = (stream_choice == "1")

    print("\n" + "=" * 50)
    print("💡 输入 exit 退出")
    print("=" * 50 + "\n")

    image_url = None
    if mode == "2":
        image_url = input("📷 请输入图片URL: ").strip()

    while True:
        try:
            if mode == "1":
                user_input = input("\n👤 你: ")
            else:
                user_input = input("\n👤 你（图片问题）: ")

            if user_input.lower() in ['exit', 'quit', '退出']:
                print("👋 再见！")
                break

            print("\n🤖 模型: ", end="")
            if mode == "1":
                client.chat(user_input, stream=stream)
            else:
                client.chat_with_image(user_input, image_url, stream=stream)

        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 出错: {e}")

if __name__ == "__main__":
    main()