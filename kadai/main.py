from db import init_db, save_message, load_recent_history
from characters.tsundere import ask_tsundere

def chat_loop():
    print("=== ツンデレギャルAI とおしゃべり開始 ===")
    print("終了するには 'exit' または 'quit' と入力してください。\n")

    while True:
        user_input = input("あなた: ")

        if user_input.lower() in ["exit", "quit"]:
            print("ツンデレ: べ、別に寂しくなんかないんだからね…！")
            break

        # ① 履歴を取得（まだ user_input は保存しない）
        history = load_recent_history()

        # ② AI に問い合わせ
        answer = ask_tsundere(user_input, history)

        # ③ 保存
        save_message("user", user_input)
        save_message("assistant", answer)

        print("ツンデレ: " + answer)


if __name__ == "__main__":
    init_db()
    chat_loop()
