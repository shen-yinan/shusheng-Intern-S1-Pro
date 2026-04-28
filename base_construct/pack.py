"""
书生大模型API调用封装
"""

import requests
import json


class InternS1Client:
    def __init__(self, api_key: str):  # 输入API
        self.api_key = api_key
        self.url = "https://chat.intern-ai.org.cn/api/v1/chat/completions"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": api_key
        }

    def chat(self, prompt: str, stream: bool = False) -> str:  #规定纯文本内容与是否流式输出
        """纯文本对话"""
        data = {
            "model": "intern-s1-pro",
            "messages": [{"role": "user", "content": prompt}],
            "stream": stream
        }

        if stream:
            return self._stream_request(data)
        else:
            return self._sync_request(data)

    def chat_with_image(self, prompt: str, image_url: str, stream: bool = False) -> str:  #输入文本内容、图片内容以及是否流式输出
        """带图片的对话"""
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
        """非流式请求"""
        response = requests.post(self.url, headers=self.headers, json=data)
        result = response.json()
        return result["choices"][0]["message"]["content"]

    def _stream_request(self, data) -> str:
        """流式请求，实时打印"""
        response = requests.post(self.url, headers=self.headers, json=data, stream=True)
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
                content = chunk['choices'][0]['delta'].get('content', '')
                if content:
                    print(content, end='', flush=True)
                    full_content += content
            except:
                pass
        print()
        return full_content


def main():
    print("=" * 50)
    print("🤖 书生大模型 Intern-S1-Pro 交互式工具")
    print("=" * 50)

    # 输入 API Key
    api_key = "sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv"

    # 创建客户端
    client = InternS1Client(api_key)
    print("\n✅ 初始化成功！")
    print("-" * 50)

    # 选择模式
    print("\n请选择模式：")
    print("1. 纯文本对话")
    print("2. 图片识别对话")
    mode = input("请输入模式: ").strip()

    # 选择流式/非流式
    print("\n请选择输出方式：")
    print("1. 流式输出（逐字显示，推荐）")
    print("2. 非流式输出（一次性显示）")
    stream_choice = input("请输入: ").strip()
    stream = (stream_choice == "1")

    print("\n" + "=" * 50)
    print("💡 提示：输入 'exit' 或 'quit' 退出程序")
    print("=" * 50 + "\n")

    # 图片模式：先输入图片URL
    image_url = None
    if mode == "2":
        image_url = input("📷 请输入图片URL: ").strip()
        if not image_url:
            print("❌ 图片URL不能为空，将切换回纯文本模式")
            mode = "1"

    # 对话循环
    while True:
        try:
            # 获取用户输入
            if mode == "1":
                user_input = input("\n👤 你: ")
            else:
                user_input = input("\n👤 你（描述图片相关的问题）: ")

            # 退出判断
            if user_input.lower() in ['exit', 'quit', '退出']:
                print("👋 再见！")
                break

            if not user_input.strip():
                print("⚠️ 请输入内容")
                continue

            # 调用模型
            print("\n🤖 模型: ", end="")

            if mode == "1":
                client.chat(user_input, stream=stream)
            else:
                client.chat_with_image(user_input, image_url, stream=stream)

        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 出错了: {e}")
            print("请检查API Key是否正确，或网络是否通畅")


if __name__ == "__main__":
    main()