import requests
import json
import time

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

    def chat(self, prompt: str, enable_reasoning: bool = True) -> str:
        """
        带思考模式开关的对话（适配网络优化版）
        :param enable_reasoning: True=开启思考模式，False=关闭思考模式
        """
        data = {
            "model": "intern-s1-pro",
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "reasoning": enable_reasoning
        }
        try:
            # 超时拉满30秒，适配你的网络环境
            response = requests.post(self.url, headers=self.headers, json=data, timeout=30)
            if response.status_code != 200:
                return f"❌ API请求失败，状态码：{response.status_code}"
            result = response.json()
            message = result["choices"][0]["message"]
            reasoning = message.get("reasoning_content", "")
            content = message.get("content", "")
            if enable_reasoning and reasoning:
                return f"【思考过程】\n{reasoning}\n\n【最终回复】\n{content}"
            else:
                return content
        except requests.exceptions.Timeout:
            return "⏰ 网络超时，请检查网络或稍后重试"
        except Exception as e:
            return f"❌ 发生异常：{str(e)}"

def main():
    print("=" * 60)
    print("🤖 书生大模型 Intern-S1-Pro 思考模式开关测试（网络优化版）")
    print("=" * 60)
    client = InternS1Client(INTERN_API_KEY)
    print("\n✅ 初始化成功！")
    print("测试用例：鸡兔同笼问题，对比开启/关闭思考模式的差异")
    print("💡 输入 exit 退出")
    print("-" * 60 + "\n")

    # 精简版测试用例，适配模型快速响应
    test_prompt = "鸡兔同笼，头35个，脚94只，求鸡兔各多少只？直接给答案和步骤，不要废话。"
    print(f"📝 测试问题：{test_prompt}")

    # 1. 开启思考模式测试
    print("\n" + "=" * 60)
    print("🔍 【开启思考模式】输出：")
    start_time = time.time()
    response_with = client.chat(test_prompt, enable_reasoning=True)
    end_time = time.time()
    print(response_with)
    print(f"\n⏱️ 耗时：{end_time - start_time:.1f}秒")

    # 2. 关闭思考模式测试
    print("\n" + "=" * 60)
    print("🚫 【关闭思考模式】输出：")
    start_time = time.time()
    response_without = client.chat(test_prompt, enable_reasoning=False)
    end_time = time.time()
    print(response_without)
    print(f"\n⏱️ 耗时：{end_time - start_time:.1f}秒")

    # 3. 对比分析
    print("\n" + "=" * 60)
    print("📊 对比分析：")
    print("1. 开启思考模式：输出完整推理过程+最终答案，可追溯思考逻辑")
    print("2. 关闭思考模式：仅输出最终答案，无推理过程，响应速度更快")
    print("3. 适用场景：")
    print("   - 开启：复杂推理、数学题、代码生成，需要可解释性")
    print("   - 关闭：简单对话、快速响应，不需要推理过程")

    # 保存对比结果到文件
    with open("reasoning_mode_test_report.txt", "w", encoding="utf-8") as f:
        f.write("思考模式开关测试报告\n")
        f.write("=" * 50 + "\n")
        f.write(f"测试问题：{test_prompt}\n\n")
        f.write("【开启思考模式】\n" + response_with + "\n\n")
        f.write("【关闭思考模式】\n" + response_without + "\n\n")
        f.write("对比分析：\n1. 开启思考模式：输出完整推理过程+最终答案，可追溯思考逻辑\n2. 关闭思考模式：仅输出最终答案，无推理过程，响应速度更快\n3. 适用场景：\n   - 开启：复杂推理、数学题、代码生成，需要可解释性\n   - 关闭：简单对话、快速响应，不需要推理过程")
    print("\n✅ 测试报告已保存为：reasoning_mode_test_report.txt")
    print("\n🎉 思考模式开关测试完成！")

if __name__ == "__main__":
    main()