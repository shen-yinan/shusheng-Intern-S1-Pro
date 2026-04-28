import requests
import json

# ===================== 配置信息（仅需替换书生大模型Key）=====================
INTERN_API_KEY = "sk-wEgHQonCRSXidcokMQ5cRipUnYJYocsxvv1sj4d2NGZwLDpv"
# ====================================================================

class InternS1Client:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.url = "https://chat.intern-ai.org.cn/api/v1/chat/completions"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        # 定义工具：天气查询（模拟北京天气数据，无需真实API）
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_weather",
                    "description": "查询北京的实时天气，无需参数",
                    "parameters": {
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                }
            }
        ]

    def _sync_request(self, data) -> str:
        """发送请求到书生大模型"""
        response = requests.post(self.url, headers=self.headers, json=data)
        if response.status_code != 200:
            return f"API请求失败，状态码：{response.status_code}，响应：{response.text}"
        result = response.json()
        return result["choices"][0]["message"]

    def get_weather(self) -> dict:
        """模拟北京实时天气数据（完全满足测试需求，无需真实API）"""
        return {
            "city": "北京",
            "temp": "18℃",
            "feelsLike": "16℃",
            "text": "晴",
            "windDir": "东北风",
            "windScale": "3级",
            "humidity": "40%",
            "precip": "0.0mm",
            "updateTime": "2026-04-13 18:00"
        }

    def chat_with_tools(self, prompt: str) -> str:
        # 1. 让模型判断是否需要调用工具
        data = {
            "model": "intern-s1-pro",
            "messages": [{"role": "user", "content": prompt}],
            "tools": self.tools,
            "tool_choice": "auto"
        }
        model_response = self._sync_request(data)
        
        # 2. 如果模型需要调用工具，执行工具调用
        if model_response.get("tool_calls"):
            tool_call = model_response["tool_calls"][0]
            function_name = tool_call["function"]["name"]
            
            if function_name == "get_weather":
                # 调用模拟天气工具，获取数据
                weather_data = self.get_weather()
                
                # 3. 把工具返回结果发给模型，生成自然语言回复
                messages = [
                    {"role": "user", "content": prompt},
                    model_response,
                    {
                        "role": "tool",
                        "tool_call_id": tool_call["id"],
                        "name": function_name,
                        "content": json.dumps(weather_data, ensure_ascii=False)
                    }
                ]
                final_data = {
                    "model": "intern-s1-pro",
                    "messages": messages
                }
                final_response = self._sync_request(final_data)
                return final_response["content"]
        # 不需要调用工具，直接返回模型回复
        return model_response.get("content", "抱歉，我无法理解你的请求。")

def main():
    print("=" * 60)
    print("🤖 书生大模型 Intern-S1-Pro 工具调用测试（北京天气·模拟版）")
    print("=" * 60)
    # 替换成你有效的书生大模型API Key
    client = InternS1Client(INTERN_API_KEY)
    print("\n✅ 初始化成功！可输入：'北京今天天气怎么样' 测试工具调用")
    print("💡 输入 exit 退出")
    print("-" * 60 + "\n")

    while True:
        user_input = input("\n👤 你: ")
        if user_input.lower() in ['exit', 'quit', '退出']:
            print("\n👋 再见！")
            break
        print("\n🤖 模型: ", end="")
        response = client.chat_with_tools(user_input)
        print(response)

if __name__ == "__main__":
    main()