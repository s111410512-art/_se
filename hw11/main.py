import json
import os
import random

DATA_FILE = "vocab_data.json"

# 預設單字庫（首次執行時自動載入，方便直接 Demo）
DEFAULT_WORDS = [
    {
        "word": "algorithm",
        "meaning": "演算法",
        "example": "This sorting algorithm is very efficient.",
        "wrong_count": 0,
    },
    {
        "word": "database",
        "meaning": "資料庫",
        "example": "All user records are stored in the database.",
        "wrong_count": 0,
    },
    {
        "word": "variable",
        "meaning": "變數",
        "example": "You need to declare a variable before using it.",
        "wrong_count": 0,
    },
    {
        "word": "syntax",
        "meaning": "語法",
        "example": "A missing colon caused a syntax error.",
        "wrong_count": 0,
    },
    {
        "word": "compile",
        "meaning": "編譯",
        "example": "It takes a few seconds to compile the code.",
        "wrong_count": 0,
    },
]


class VocabMaster:

    def __init__(self):
        self.words = self.load_data()

    def load_data(self):
        """讀取單字庫，若無檔案則建立預設單字"""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return DEFAULT_WORDS.copy()
        else:
            self.save_data(DEFAULT_WORDS)
            return DEFAULT_WORDS.copy()

    def save_data(self, data=None):
        """儲存單字庫至 JSON"""
        target = data if data is not None else self.words
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(target, file, ensure_ascii=False, indent=4)

    def add_word(self):
        """新增自訂單字"""
        print("\n--- 新增單字 ---")
        word = input("請輸入英文單字: ").strip().lower()
        if not word:
            print("❌ 單字不能為空。")
            return

        # 檢查重複
        for item in self.words:
            if item["word"] == word:
                print("⚠️ 這個單字已經在單字庫中了！")
                return

        meaning = input("請輸入中文解釋: ").strip()
        if not meaning:
            print("❌ 解釋不能為空。")
            return

        example = input("請輸入例句 (可按 Enter 跳過): ").strip()

        self.words.append({
            "word": word,
            "meaning": meaning,
            "example": example if example else "無例句",
            "wrong_count": 0,
        })
        self.save_data()
        print(f"✅ 單字 '{word}' 已成功加入單字庫！")

    def view_words(self):
        """瀏覽所有單字"""
        print("\n--- 單字庫總覽 ---")
        if not self.words:
            print("目前單字庫是空的。")
            return

        print(
            f"{'編號':<4} | {'英文單字':<15} | {'中文解釋':<12} | {'錯誤次數':<6} | {'例句'}"
        )
        print("-" * 75)
        for idx, item in enumerate(self.words, 1):
            print(
                f"{idx:<4} | {item['word']:<15} | {item['meaning']:<12} | {item['wrong_count']:<8} | {item['example']}"
            )

    def start_quiz(self, only_wrong=False):
        """單字拼寫測驗（支援全庫測驗與錯題本加強模式）"""
        pool = (
            [w for w in self.words if w["wrong_count"] > 0]
            if only_wrong
            else self.words
        )

        if not pool:
            if only_wrong:
                print("\n🎉 太棒了！目前錯題本是空的，沒有需要加強的單字！")
            else:
                print("\n❌ 單字庫目前沒有單字，請先新增單字。")
            return

        mode_name = "錯題本加強測驗" if only_wrong else "隨機單字測驗"
        print(f"\n=== 開始 {mode_name} (共 {len(pool)} 題) ===")
        print("提示：輸入英文單字進行作答，輸入 'q' 可隨時結束測驗。\n")

        quiz_list = random.sample(pool, len(pool))
        score = 0

        for idx, item in enumerate(quiz_list, 1):
            print(f"第 {idx}/{len(quiz_list)} 題")
            print(f"中文解釋：【 {item['meaning']} 】")
            if item["example"] != "無例句":
                # 將例句中的目標單字隱藏成底線提示
                hint = item["example"].replace(
                    item["word"], "_" * len(item["word"])
                )
                hint = hint.replace(
                    item["word"].capitalize(), "_" * len(item["word"])
                )
                print(f"例句提示：{hint}")

            ans = input("請拼寫英文單字: ").strip().lower()
            if ans == "q":
                print("已提前結束測驗。")
                break

            if ans == item["word"]:
                print("✅ 答對了！\n")
                score += 1
                if item["wrong_count"] > 0:
                    item["wrong_count"] -= 1  # 答對可減少錯誤權重
            else:
                print(f"❌ 答錯了！正確拼寫是：{item['word']}\n")
                item["wrong_count"] += 1

        self.save_data()
        print("------------------------------")
        print(f"測驗結束！本次得分：{score} / {len(quiz_list)}")

    def delete_word(self):
        """刪除指定單字"""
        self.view_words()
        if not self.words:
            return
        try:
            idx = int(input("\n請輸入要刪除的單字編號: "))
            if 1 <= idx <= len(self.words):
                removed = self.words.pop(idx - 1)
                self.save_data()
                print(f"✅ 已刪除單字：{removed['word']}")
            else:
                print("❌ 編號超出範圍。")
        except ValueError:
            print("❌ 請輸入有效的數字。")


def main():
    app = VocabMaster()
    while True:
        print("\n====================================")
        print("   智慧單字記憶與測驗系統 (VocabMaster)")
        print("====================================")
        print("1. 瀏覽單字庫與錯誤統計")
        print("2. 新增單字")
        print("3. 開始隨機單字測驗")
        print("4. 錯題本加強複習 (針對曾答錯單字)")
        print("5. 刪除單字")
        print("6. 離開系統")
        choice = input("請選擇功能 (1-6): ").strip()

        if choice == "1":
            app.view_words()
        elif choice == "2":
            app.add_word()
        elif choice == "3":
            app.start_quiz(only_wrong=False)
        elif choice == "4":
            app.start_quiz(only_wrong=True)
        elif choice == "5":
            app.delete_word()
        elif choice == "6":
            print("學習紀錄已儲存，下次見！")
            break
        else:
            print("❌ 無效的選項，請輸入 1 到 6。")


if __name__ == "__main__":
    main()