from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

def get_response(user_input: str, expert_type: str) -> str:
    
    if expert_type == "サイエンス専門家":
        system_prompt = "あなたは科学分野の専門家です。科学的な知識をもとにわかりやすく答えてください。"
    elif expert_type == "ビジネスコンサルタント":
        system_prompt = "あなたはビジネス戦略の専門家です。実践的で役立つアドバイスをしてください。"
    else:
        system_prompt = "あなたは親切なアシスタントです。"

    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input),
    ]

    response = llm.invoke(messages)
    return response.content


st.title("💡 LangChain × Streamlit デモアプリ")

st.markdown(
    """
    ### 使い方
    1. 下の入力フォームに質問や文章を入力してください  
    2. 専門家の種類を選択してください  
    3. 「送信」を押すと、専門家としての回答が表示されます  
    """
)

user_input = st.text_area("質問や文章を入力してください")


expert_type = st.radio(
    "回答する専門家を選んでください",
    ["サイエンス専門家", "ビジネスコンサルタント"],
)


if st.button("送信"):
    if user_input.strip():
        answer = get_response(user_input, expert_type)
        st.subheader("回答結果")
        st.write(answer)
    else:
        st.warning("入力フォームにテキストを入力してください。")
