from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR / "image"

DEFAULT_IMAGE = "4.gif"
NO_TEXTS = [
    "你再想想嘛",
    "豆沙也可以",
    "那蛋黄肉粽呢",
    "真的不考虑吗",
    "我会馋哭的",
]
NO_IMAGE_BY_COUNT = {
    1: "1.gif",
    2: "5.gif",
    3: "7.gif",
    4: "3.gif",
}


def current_image(clicks: int) -> Path:
    if clicks >= 5:
        return IMAGE_DIR / "6.gif"
    return IMAGE_DIR / NO_IMAGE_BY_COUNT.get(clicks, DEFAULT_IMAGE)


def current_no_text(clicks: int) -> str:
    if clicks <= 0:
        return "暂时不买"
    return NO_TEXTS[min(clicks, len(NO_TEXTS)) - 1]


st.set_page_config(
    page_title="端午节，可以给我买粽子吗？",
    page_icon="🍃",
    layout="centered",
)

if "no_clicks" not in st.session_state:
    st.session_state.no_clicks = 0
if "accepted" not in st.session_state:
    st.session_state.accepted = False
if "celebrated" not in st.session_state:
    st.session_state.celebrated = False

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #f8f2df 0%, #eef8e8 100%);
    }
    .block-container {
        max-width: 760px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .festival-card {
        background: rgba(255, 255, 255, 0.92);
        border-radius: 28px;
        padding: 28px 24px;
        box-shadow: 0 18px 45px rgba(75, 109, 77, 0.15);
        text-align: center;
    }
    .festival-tag {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 999px;
        background: #dff1de;
        color: #2f6b3b;
        font-weight: 600;
        margin-bottom: 10px;
    }
    .festival-title {
        color: #2d5036;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.25rem;
    }
    .festival-subtitle {
        color: #55735e;
        font-size: 1rem;
        margin-bottom: 1.2rem;
    }
    .tip-text {
        color: #55735e;
        margin-top: 1rem;
        font-size: 0.96rem;
    }
    .success-card {
        background: rgba(255, 255, 255, 0.94);
        border-radius: 30px;
        padding: 32px 24px;
        text-align: center;
        box-shadow: 0 18px 45px rgba(75, 109, 77, 0.16);
    }
    .success-title {
        color: #255b31;
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }
    .success-text {
        color: #4d6d55;
        font-size: 1.05rem;
        margin-bottom: 1.2rem;
    }
    .stButton > button {
        width: 100%;
        border-radius: 14px;
        border: none;
        min-height: 3rem;
        font-size: 1.05rem;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if st.session_state.accepted:
    if not st.session_state.celebrated:
        st.balloons()
        st.session_state.celebrated = True

    st.markdown(
        """
        <div class="success-card">
            <div class="festival-tag">端午安康</div>
            <div class="success-title">好耶，那就一起去买粽子吧！</div>
            <div class="success-text">甜粽咸粽都安排上，你负责点头，我负责开心。</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.image(str(IMAGE_DIR / "8.gif"), width=280)
    if st.button("重新选择一次"):
        st.session_state.no_clicks = 0
        st.session_state.accepted = False
        st.session_state.celebrated = False
        st.rerun()
else:
    st.markdown(
        """
        <div class="festival-card">
            <div class="festival-tag">端午节主题</div>
            <div class="festival-title">端午节，可以给我买粽子吗？</div>
            <div class="festival-subtitle">今天想吃一只软软糯糯的粽子，拜托拜托。</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.image(str(current_image(st.session_state.no_clicks)), width=220)
    st.caption("每点一次“不买”，我都会更努力地争取一下。")

    yes_weight = min(2 + st.session_state.no_clicks, 7)
    no_weight = max(1, 4 - min(st.session_state.no_clicks, 3))
    yes_col, no_col = st.columns([yes_weight, no_weight], vertical_alignment="center")

    with yes_col:
        if st.button("买，马上买", type="primary"):
            st.session_state.accepted = True
            st.rerun()

    with no_col:
        if st.button(current_no_text(st.session_state.no_clicks)):
            st.session_state.no_clicks += 1
            st.rerun()

    if st.session_state.no_clicks > 0:
        st.markdown(
            f"<div class='tip-text'>已经拒绝了 {st.session_state.no_clicks} 次，但我还是觉得粽子值得被认真考虑。</div>",
            unsafe_allow_html=True,
        )
