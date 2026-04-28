import requests
import json
import pandas as pd
import numpy as np
import time

# ===================== 配置信息（替换成你的有效Key）=====================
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

    def chat(self, prompt: str) -> str:
        # 极致精简请求体，只保留核心参数
        data = {
            "model": "intern-s1-pro",
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "temperature": 0.1  # 降低随机性，加速模型回复
        }
        try:
            # 超时时间拉到30秒，给足网络时间
            response = requests.post(self.url, headers=self.headers, json=data, timeout=30)
            if response.status_code != 200:
                return f"❌ API请求失败，状态码：{response.status_code}，响应：{response.text[:200]}"
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except requests.exceptions.Timeout:
            return "⏰ 网络超时，请检查网络（关闭代理/VPN，换纯净热点）"
        except Exception as e:
            return f"❌ 异常：{str(e)}"

def generate_ultra_light_seismic_data():
    """极致精简数据：仅50个点，模型秒处理"""
    np.random.seed(42)
    time_axis = np.linspace(0, 10, 50)
    noise = np.random.normal(0, 0.5, len(time_axis))
    mask = (time_axis >= 5) & (time_axis <= 6)
    seismic = np.zeros_like(time_axis)
    seismic[mask] = 5 * np.sin(2 * np.pi * 5 * time_axis[mask])
    return pd.DataFrame({"time(s)": time_axis, "amplitude": noise + seismic})

def main():
    print("=" * 60)
    print("🤖 书生大模型 - 时序数据分析（真实API·终极优化版）")
    print("=" * 60)

    client = InternS1Client(INTERN_API_KEY)
    print("\n✅ 初始化成功！正在生成极致精简地震波数据...")

    df = generate_ultra_light_seismic_data()

    print("\n📊 数据概览（前10行）：")
    print(df.head(10).to_string(index=False))

    # 极致精简Prompt，只问核心，模型秒回
    prompt = f"""
    数据：{df.to_string(index=False)}
    请直接回答：
    1. 异常时间区间？
    2. 是否为地震？
    3. 异常特征？
    用3句话以内回答，不要多余内容。
    """

    print("\n🚀 正在调用真实API分析数据（超时30秒）...\n")
    start_time = time.time()

    response = client.chat(prompt)

    end_time = time.time()
    print(f"✅ 分析完成！耗时: {end_time - start_time:.1f}秒")
    print("-" * 40)
    print("📈 模型真实回复：")
    print(response)
    print("-" * 40)

    with open("seismic_analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(f"真实API调用，耗时: {end_time - start_time:.1f}秒\n")
        f.write("="*30 + "\n")
        f.write("模型真实回复:\n" + response)
    print("\n📁 真实分析报告已保存")

if __name__ == "__main__":
    main()