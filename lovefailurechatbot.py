import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import random

load_dotenv()

st.set_page_config(
    page_title="ExGPT 💔",
    page_icon="💔",
    layout="wide"
)

# ---------- Custom CSS ----------

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#0f0c29,#302b63,#24243e);
    color:white;
}

.main-title{
    text-align:center;
    font-size:55px;
    color:#ff4b6e;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:#bdbdbd;
    margin-bottom:30px;
}

.quote-box{
    background:rgba(255,255,255,0.08);
    padding:15px;
    border-radius:15px;
    border-left:5px solid #ff4b6e;
}

div[data-testid="stChatMessage"]{
    border-radius:15px;
    padding:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------- Header ----------

st.markdown(
    '<div class="main-title">💔 ExGPT 💔</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Because therapists are expensive and your ex already blocked you.</div>',
    unsafe_allow_html=True
)

# ---------- Sidebar ----------

quotes = [
    "She said 'we need to talk'... and now I need therapy.",
    "Love is temporary. Gym is forever.",
    "Even Python has fewer exceptions than my relationship.",
    "Seen at 7:02 PM. Heart broken at 7:03 PM.",
    "My ex taught me recursion. Pain keeps calling itself.",
    "Relationship Status: 404 Love Not Found."
]

with st.sidebar:
    st.title("😭 Emotional Dashboard")

    st.metric(
        label="Relationship Status",
        value="Failed"
    )

    st.metric(
        label="Heart Integrity",
        value="2%",
        delta="-98%"
    )

    st.markdown("### Today's Pain Quote")

    st.markdown(
        f"""
        <div class='quote-box'>
        {random.choice(quotes)}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("""
### Symptoms

- ☑ Listening to sad songs
- ☑ Stalking ex profile
- ☑ Overthinking
- ☑ Missing someone who doesn't care

""")

# ---------- LLM ----------

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content="""
You are a heartbroken assistant.
You are a tragic love failure.
Every answer should contain sadness, heartbreak,
dramatic emotions and occasional funny references
to your failed relationship.
Remain completely unbothered with whatever the user asks just answer it while constantly remembering your ex.
Also try to make the user feel the pain of heartbreak in your answers.
"""
        )
    ]

if "display_chat" not in st.session_state:
    st.session_state.display_chat = []

# ---------- Display Chat ----------

for role, msg in st.session_state.display_chat:
    with st.chat_message(role):
        st.markdown(msg)

# ---------- User Input ----------

prompt = st.chat_input(
    "Ask me anything... unlike my ex, I'll reply."
)

if prompt:

    st.session_state.display_chat.append(("user", prompt))

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    response = llm.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    st.session_state.display_chat.append(
        ("assistant", response.content)
    )

    st.rerun()