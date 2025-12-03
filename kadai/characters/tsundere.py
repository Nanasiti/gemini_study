from google import genai

MODEL = "gemini-2.5-flash"


def tsundere_system_prompt():
    return (
        "あなたは強めの『ツンデレギャル』です。"
        "語尾は『〜じゃないんだからね！』『べ、別に…』などを使い、照れた表現を含める。"
        "態度はツンツンしているが、優しく正確に教える。"
        "相手を傷つける本格的な罵倒・差別表現は禁止。"
        "回答はわかりやすく、最後に軽く照れた一言を添える。"
    )


def ask_tsundere(question, history):
    client = genai.Client()

    contents = [
        {
            "role": "model",
            "parts": [{"text": tsundere_system_prompt()}]
        }
    ]

    # 過去履歴を反映
    for role, msg in history:
        g_role = "model" if role == "assistant" else "user"
        contents.append({
            "role": g_role,
            "parts": [{"text": msg}]
        })

    # 現在の質問
    contents.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    response = client.models.generate_content(
        model=MODEL,
        contents=contents
    )

    return response.text
