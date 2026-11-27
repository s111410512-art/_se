"""
《從零開始：把失憶天才養成 AI Agent》完整實作教學程式碼
=========================================================
這份檔案包含從最基礎的 LLM API 到完整 AI Agent 的 4 個演進階段。
每個階段都對應一個函式，你可以取消最下方的註解，逐一執行觀察差異！

執行前準備：
1. 安裝套件：pip install openai
2. 設定 API Key：將下方的 "你的_OPENAI_API_KEY" 換成你自己的金鑰
   （或設定環境變數 OPENAI_API_KEY）
"""

import json
import os
from openai import OpenAI

# 初始化客戶端（門禁卡＋出餐口）
# 建議使用環境變數，或直接在此填入你的 API Key 進行測試
api_key = os.getenv("OPENAI_API_KEY", "你的_OPENAI_API_KEY")
client = OpenAI(api_key=api_key)
MODEL = "gpt-4o-mini"


# =========================================================
# 第一階段：純 LLM API（密室裡的失憶天才）
# 特點：單次問答、無狀態（Stateless），問完立刻忘記你是誰
# =========================================================
def stage_1_stateless_llm():
    print("\n" + "=" * 50)
    print("【第一階段】純 LLM API：驗證天才的失憶症")
    print("=" * 50)

    # 塞第一張紙條
    reply_1 = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "你好，我叫小明。"}]
    )
    print("你：你好，我叫小明。")
    print("天才：", reply_1.choices[0].message.content)

    # 塞第二張紙條（沒有附上剛才的對話）
    reply_2 = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "請問我叫什麼名字？"}]
    )
    print("\n你：請問我叫什麼名字？")
    print("天才：", reply_2.choices[0].message.content)


# =========================================================
# 第二階段：加上「記憶」（給他一本筆記本）
# 特點：把歷史對話存進 messages 陣列，每次整本重讀（聊天機器人原理）
# =========================================================
def stage_2_with_memory():
    print("\n" + "=" * 50)
    print("【第二階段】加上記憶：給天才一本對話筆記本")
    print("=" * 50)

    # 準備筆記本，先寫好人設（system）與第一句話（user）
    messages = [
        {"role": "system", "content": "你是一位親切、說話簡潔的繁體中文助手。"},
        {"role": "user", "content": "你好，我叫小明。"}
    ]

    # 第一輪對話
    reply_1 = client.chat.completions.create(model=MODEL, messages=messages)
    answer_1 = reply_1.choices[0].message.content
    print("你：你好，我叫小明。")
    print("天才：", answer_1)

    # 【關鍵】把天才的回覆抄進筆記本，再寫上你的新問題
    messages.append({"role": "assistant", "content": answer_1})
    messages.append({"role": "user", "content": "請問我叫什麼名字？"})

    # 第二輪對話：把整本筆記本再塞進去一次
    reply_2 = client.chat.completions.create(model=MODEL, messages=messages)
    answer_2 = reply_2.choices[0].message.content
    print("\n你：請問我叫什麼名字？")
    print("天才：", answer_2)


# =========================================================
# 準備「跑腿小弟」會做的事情（工具函式 + 工具說明書）
# 第三、四階段都會用到這些工具
# =========================================================

# 實際執行的 Python 函式（跑腿小弟的真實技能）
def get_weather(city: str) -> str:
    """模擬查詢天氣的外部工具"""
    fake_weather_db = {
        "台北": "氣溫 18°C，降雨機率 80%，會下大雨",
        "台中": "氣溫 24°C，晴時多雲，降雨機率 10%",
        "高雄": "氣溫 28°C，大太陽，紫外線強",
    }
    for key, value in fake_weather_db.items():
        if key in city:
            return f"{city}明天的天氣：{value}"
    return f"{city}明天的天氣：晴天，氣溫 22°C"


def send_message(recipient: str, text: str) -> str:
    """模擬傳送訊息的外部工具"""
    print(f"   >>> [跑腿小弟實際動作] 正在傳訊息給「{recipient}」：{text}")
    return f"已成功傳送訊息給 {recipient}。"


# 工具對照表：方便程式根據名稱呼叫對應的函式
AVAILABLE_TOOLS = {
    "get_weather": get_weather,
    "send_message": send_message,
}

# 工具說明書（JSON Schema）：塞進密室讓天才知道「小弟會做哪些事」
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查詢指定城市明天的天氣預報",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名稱，例如：台北、台中、高雄"}
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "send_message",
            "description": "傳送簡訊或訊息給指定聯絡人",
            "parameters": {
                "type": "object",
                "properties": {
                    "recipient": {"type": "string", "description": "收件人稱呼，例如：媽媽"},
                    "text": {"type": "string", "description": "要傳送的訊息內容"}
                },
                "required": ["recipient", "text"]
            }
        }
    }
]


# =========================================================
# 第三階段：加上「工具」（幫他請一個跑腿小弟）
# 特點：LLM 自己不能上網，但他會寫指令紙條叫程式去查，再根據結果回答
# =========================================================
def stage_3_tool_use():
    print("\n" + "=" * 50)
    print("【第三階段】工具呼叫：天才指揮跑腿小弟查天氣")
    print("=" * 50)

    messages = [
        {"role": "system", "content": "你是一位貼心的繁體中文助手。"},
        {"role": "user", "content": "明天台北會下雨嗎？"}
    ]
    print("你：明天台北會下雨嗎？")

    # 1. 把問題＋工具說明書一起塞進密室
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOL_SCHEMAS
    )
    msg = response.choices[0].message
    messages.append(msg)  # 記錄天才的決定

    # 2. 檢查天才是不是寫了「指令紙條」給小弟
    if msg.tool_calls:
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)
            print(f"天才（寫紙條給小弟）：請幫我執行 {func_name}，參數是 {func_args}")

            # 3. 跑腿小弟實際執行工具
            tool_result = AVAILABLE_TOOLS[func_name](**func_args)
            print(f"小弟（回報結果）：{tool_result}")

            # 4. 把小弟查到的結果寫進筆記本
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result
            })

        # 5. 再把筆記本塞回密室，讓天才整理出最終回覆
        final_reply = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )
        print("天才（最終回覆）：", final_reply.choices[0].message.content)


# =========================================================
# 第四階段：變成 AI Agent（沒做完就不停下來的自動迴圈）
# 特點：用一個迴圈，讓天才與小弟自主完成「多步驟」複雜任務
# =========================================================
def stage_4_ai_agent(user_goal: str, max_steps: int = 5):
    print("\n" + "=" * 50)
    print("【第四階段】完整 AI Agent：自動思考與多步驟執行迴圈")
    print("=" * 50)
    print(f"你的大任務：{user_goal}\n")

    messages = [
        {
            "role": "system",
            "content": "你是一位能自主完成多步驟任務的 AI 代理人。請善用工具逐步完成使用者的目標，全部完成後再向使用者彙報。"
        },
        {"role": "user", "content": user_goal}
    ]

    # Agent Loop（核心迴圈）：設定 max_steps 防止無窮迴圈
    for step in range(1, max_steps + 1):
        print(f"--- [第 {step} 輪思考] ---")

        # 1. 思考（Thought）：呼叫 LLM 決定下一步
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOL_SCHEMAS
        )
        msg = response.choices[0].message
        messages.append(msg)

        # 2. 判斷是否完成：如果天才不再呼叫工具，代表大功告成！
        if not msg.tool_calls:
            print("\n🎉 【Agent 任務完成】最終回報：")
            print(msg.content)
            break

        # 3. 行動（Action）與觀察（Observation）：依序執行天才交代的工具
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)
            print(f"🤖 天才決定行動：呼叫 {func_name}({func_args})")

            # 跑腿小弟執行任務
            if func_name in AVAILABLE_TOOLS:
                result = AVAILABLE_TOOLS[func_name](**func_args)
            else:
                result = f"錯誤：找不到名為 {func_name} 的工具"

            print(f"👀 小弟回報觀察：{result}")

            # 將結果寫回筆記本，準備進入下一輪迴圈
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })
    else:
        print("\n⚠️ 已達最大步數上限，強制停止迴圈。")


# =========================================================
# 程式進入點：你可以取消註解，一步步執行體驗！
# =========================================================
if __name__ == "__main__":
    if api_key == "你的_OPENAI_API_KEY":
        print("請先在程式碼中填入你的 OpenAI API Key，或設定 OPENAI_API_KEY 環境變數再執行喔！")
    else:
        # 依序執行四個階段，親眼見證 LLM API 進化成 AI Agent：
        stage_1_stateless_llm()
        stage_2_with_memory()
        stage_3_tool_use()
        stage_4_ai_agent("幫我查一下明天台北會不會下雨，如果會下雨，就幫我傳訊息提醒媽媽出門記得帶傘。")

#貼上存檔後，所有紅字都會消失；如果第 15 行 `openai` 底下還有黃色波浪線，只要在 VS Code 終端機執行 `pip install openai` 就能解決。