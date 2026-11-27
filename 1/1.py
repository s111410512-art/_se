from openai import OpenAI

# 1. 準備門禁卡（API Key），打開跟密室溝通的窗口
client = OpenAI(api_key="你的秘密鑰匙")

# 2. 塞第一張紙條進去
reply_1 = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "我叫小明。"}]
)
print("天才第一次回：", reply_1.choices[0].message.content)

# 3. 塞第二張紙條進去
reply_2 = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "請問我叫什麼名字？"}]
)
print("天才第二次回：", reply_2.choices[0].message.content)