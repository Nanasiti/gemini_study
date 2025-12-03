import streamlit as st
from src.character_loader import load_characters
from src.memory import init_memory, add_message, get_messages
from src.api import client, model
from google.genai import types

st.title("🎭 キャラ付き Gemini Chat")

# メモリ初期化
init_memory()

# キャラクター選択
characters = load_characters()
character_name = st.sidebar.selectbox("キャラクターを選択", list(characters.keys()))
system_prompt = characters[character_name]

st.sidebar.write(f"### 現在のキャラ: {character_name}")

# これまでの会話を表示
for message in get_messages():
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 入力欄
if prompt := st.chat_input("メッセージを入力してください"):
    # ユーザーメッセージ
    add_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini 用のコンテント生成
    # `system` ロールは SDK でサポートされていないため、role を指定せずに最初のコンテントとして渡す
    # サーバー側が role の省略を許容しない可能性があるため、初期プロンプトも 'user' ロールで渡す
    contents = [
        types.Content(role="user", parts=[types.Part(text=system_prompt)])
    ]

    for msg in get_messages():
        msg_role = msg.get("role")
        # SDK accepts only 'user' or 'model' for Content.role. Normalize roles:
        if msg_role == "user":
            contents.append(types.Content(role="user", parts=[types.Part(text=msg["content"]) ]))
        elif msg_role in ("assistant", "model"):
            contents.append(types.Content(role="model", parts=[types.Part(text=msg["content"]) ]))
        else:
            # For unknown/custom roles, treat them as 'user' to satisfy the API requirement
            contents.append(types.Content(role="user", parts=[types.Part(text=msg["content"]) ]))

    # デバッグ: contents の中身をログ出力して不正な role がないか確認
    print('--- DEBUG: sending contents to generate_content ---')
    for i, c in enumerate(contents):
        role = getattr(c, 'role', None)
        text = c.parts[0].text if c.parts and len(c.parts) > 0 else None
        print(f'[{i}] role={role!r} text={text!r}')

    response = client.models.generate_content(
        model=model,
        contents=contents,
        config={}
    )

    reply = response.text
    add_message("assistant", reply)

    # 画面に表示
    with st.chat_message("assistant"):
        st.markdown(reply)
