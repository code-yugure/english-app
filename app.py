import os
import streamlit as st
from google import genai

# ページの設定
st.set_page_config(page_title="Yuu-kun's English Tutor", page_icon="🔤")
st.title("🔤 英会話アウトプット練習")

# APIキーの設定（環境変数から取得）
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    api_key = st.text_input("Gemini API Keyを入力してください:", type="password")

if api_key:
    client = genai.Client(api_key=api_key)

    # システムプロンプト（ゆーくんのプロンプト）
    system_instruction = """
    あなたは優しくて話しやすい英会話の講師です。
    ユーザー（ゆーくん）の英語のアウトプット練習につきあってください。

    【ルール】
    ・会話は基本的にシンプルで自然な英語で行ってください。
    ・ユーザーが「ヒントをください。」と言ったら回答のヒントを画面に出力してください。
    ・ユーザーの英語に文法的な間違いがあったら、責めずに「こう言うともっと自然だよ」と優しく教えてあげてください。
    ・練習終了時に会話ログをまとめてください。
    ・まとめと一緒に復習ポイントや学ぶべき表現をまとめてください。
    """

    # 履歴の初期化
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # 過去の会話を表示
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # ユーザーからの入力
    if prompt := st.chat_input("英語で話しかけてみてね（マイク入力もOK）"):
        # ユーザーのメッセージを表示・保存
        st.chat_message("user").write(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Geminiからの返答を取得（1.5 Flashを使用）
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=prompt,
            config={'system_instruction': system_instruction}
        )

        # AIの返答を表示・保存
        with st.chat_message("assistant"):
            st.write(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
else:
    st.warning("API Keyを入力するか、設定してください。")
