streamlit>=1.37
streamlit-local-storage

# main.py
# '두근두근 급식실' 스트림릿 앱 (최종 정리 버전)
# 기능: 메뉴 그림 + 하트 투표 + 1인 1투표(브라우저 기록) + 급식실 배경

import threading
import streamlit as st
from streamlit_local_storage import LocalStorage

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖")

# 2. 급식실 분위기 꾸미기 (CSS: 색, 배경, 모양을 정해 주는 꾸미기 언어)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF8E7;
        background-image:
            linear-gradient(rgba(255, 183, 77, 0.12) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 183, 77, 0.12) 1px, transparent 1px);
        background-size: 32px 32px;
    }
    h1, h2, h3 {
        color: #8D4B1F !important;
    }
    div[data-testid="stHorizontalBlock"] {
        background-color: #FFFFFF;
        border: 2px solid #F3D9A4;
        border-radius: 16px;
        padding: 8px 12px;
        margin-bottom: 8px;
        box-shadow: 0 2px 6px rgba(141, 75, 31, 0.15);
        align-items: center;
    }
    div[data-testid="stImage"] img {
        border-radius: 12px;
    }
    div[data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
        font-weight: 600;
        color: #5D3A1A;
    }
    div[data-testid="stButton"] button {
        background-color: #FFE0E6;
        border: 2px solid #FF8FA3;
        border-radius: 999px;
        color: #C2185B;
        font-weight: 700;
    }
    div[data-testid="stButton"] button:hover:not(:disabled) {
        background-color: #FFC1CC;
        border-color: #FF5C7A;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 제목과 날짜
st.title("🍚 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 메뉴 이름과 그림 주소
menu_list = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"),
]


# 5. 모든 접속자가 함께 쓰는 서버 저장소 (하트 수 합계)
#    서버를 재시작(Reboot)하면 0으로 초기화돼요.
@st.cache_resource
def get_store():
    return {"hearts": [0] * len(menu_list), "lock": threading.Lock()}


store = get_store()

# 6. 브라우저 저장소 연결 (내 브라우저에 "투표했어요" 표시 저장)
STORAGE_KEY = "lunch_vote_1203"
local_storage = LocalStorage()
saved_vote = local_storage.getItem(STORAGE_KEY)


def to_index(value):
    """저장된 값을 메뉴 번호(정수)로 바꿔요. 바꿀 수 없으면 None."""
    try:
        number = int(value)
        if 0 <= number < len(menu_list):
            return number
    except (TypeError, ValueError):
        pass
    return None


# 방금 투표했다면 session_state 값을, 아니면 브라우저에 저장된 값을 사용해요.
my_vote = st.session_state.get("my_vote", to_index(saved_vote))


# 7. 하트 버튼을 눌렀을 때 실행되는 함수
def add_heart(index):
    if st.session_state.get("my_vote") is not None:
        return  # 이미 투표했으면 아무것도 하지 않아요
    with store["lock"]:
        store["hearts"][index] += 1
    st.session_state["my_vote"] = index


# 8. 안내 문구
if my_vote is None:
    st.info("가장 맛있어 보이는 메뉴에 하트를 눌러 주세요. 투표는 한 번만 할 수 있어요!")
else:
    st.success(f"투표 완료! 내가 고른 메뉴: 💖 {menu_list[my_vote][0]}")

# 9. 메뉴를 한 줄씩 보여주기 (그림 / 이름 / 하트 버튼)
for i, (name, image_url) in enumerate(menu_list):
    col_image, col_name, col_button = st.columns([1, 2, 2])

    with col_image:
        st.image(image_url, width=100)

    with col_name:
        st.write(f"🍽️ {name}")

    with col_button:
        st.button(
            f"❤️ {store['hearts'][i]}",
            key=f"heart_button_{i}",
            on_click=add_heart,
            args=(i,),
            disabled=(my_vote is not None),
        )

# 10. 투표했다면 내 브라우저에도 기록하기
if st.session_state.get("my_vote") is not None:
    local_storage.setItem(STORAGE_KEY, st.session_state["my_vote"], key="save_vote")
