import streamlit as st

# ------------------------------------------------------------
# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="💖")

# ------------------------------------------------------------
# 2. 앱 제목과 날짜 보여주기
# ------------------------------------------------------------
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# ------------------------------------------------------------
# 3. 메뉴 이름과 그림 주소를 리스트로 저장
#    - 리스트 안의 각 항목은 (메뉴 이름, 그림 주소) 한 쌍이에요.
# ------------------------------------------------------------
menu_list = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"),
]

# ------------------------------------------------------------
# 4. 하트 수 저장 공간 만들기
#    - 메뉴 개수만큼 0을 넣은 리스트를 만들어요. (예: [0, 0, 0, ...])
#    - 번호(index)로 하트 수를 찾기 때문에 이름이 같아도 헷갈리지 않아요.
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state["hearts"] = [0] * len(menu_list)


# ------------------------------------------------------------
# 5. 버튼을 눌렀을 때 실행되는 함수
#    - 눌린 메뉴의 번호(index)에 해당하는 하트 수를 1 올려요.
# ------------------------------------------------------------
def add_heart(index):
    st.session_state["hearts"][index] += 1


# ------------------------------------------------------------
# 6. 메뉴를 한 줄씩 보여주기
#    - enumerate는 번호(0, 1, 2, ...)와 항목을 함께 꺼내 줘요.
#    - 한 줄을 세 칸(그림 / 메뉴 이름 / 버튼)으로 나눠요.
# ------------------------------------------------------------
for i, (name, image_url) in enumerate(menu_list):
    col_image, col_name, col_button = st.columns([1, 2, 2])

    # 왼쪽 칸: 메뉴 그림 보여주기
    with col_image:
        st.image(image_url, width=100)

    # 가운데 칸: 메뉴 이름을 글자로 보여주기
    with col_name:
        st.write(f"🍽️ {name}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수가 보임)
    with col_button:
        st.button(
            f"❤️ {st.session_state['hearts'][i]}",
            key=f"heart_button_{i}",   # 번호가 다르니 key도 항상 달라요
            on_click=add_heart,        # 눌렀을 때 실행할 함수
            args=(i,),                 # 함수에 넘겨줄 값(메뉴 번호)
        )
# main.py
# '두근두근 급식실' 스트림릿 앱 (급식실 배경 꾸미기 버전)
# - 투표 여부를 각자 브라우저(localStorage)에 저장해서
#   같은 와이파이를 써도 기기마다 따로 투표할 수 있어요.
# - 하트 수는 모든 접속자가 함께 쓰는 서버 저장소에 모아요.

import threading
import streamlit as st
from streamlit_local_storage import LocalStorage

# ------------------------------------------------------------
# 1. 페이지 기본 설정
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="💖")

# ------------------------------------------------------------
# 2. 급식실 분위기 꾸미기 (CSS)
#    - CSS는 색, 배경, 모양을 정해 주는 웹 꾸미기 언어예요.
#    - 배경: 따뜻한 크림색 + 식당 타일 느낌의 체크무늬
#    - 메뉴 한 줄(식판 칸) 꾸미기는 아래 카드 스타일에서 해요.
#    - 스트림릿 버전에 따라 일부 꾸밈이 달리 보일 수 있어요.
# ------------------------------------------------------------
st.markdown(
    """
    <style>
    /* 전체 배경: 크림색 바탕에 은은한 체크무늬(급식실 타일 느낌) */
    .stApp {
        background-color: #FFF8E7;
        background-image:
            linear-gradient(rgba(255, 183, 77, 0.12) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 183, 77, 0.12) 1px, transparent 1px);
        background-size: 32px 32px;
    }

    /* 제목과 부제목 색: 따뜻한 주황 갈색 */
    h1, h2, h3 {
        color: #8D4B1F !important;
    }

    /* 메뉴 한 줄을 식판 칸처럼 보이게 하는 카드 스타일 */
    div[data-testid="stHorizontalBlock"] {
        background-color: #FFFFFF;
        border: 2px solid #F3D9A4;
        border-radius: 16px;
        padding: 8px 12px;
        margin-bottom: 8px;
        box-shadow: 0 2px 6px rgba(141, 75, 31, 0.15);
        align-items: center;
    }

    /* 그림 모서리를 둥글게 */
    div[data-testid="stImage"] img {
        border-radius: 12px;
    }

    /* 메뉴 이름 글자 */
    div[data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
        font-weight: 600;
        color: #5D3A1A;
    }

    /* 하트 버튼: 분홍색 둥근 버튼 */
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
    unsafe_allow_html=True,  # HTML/CSS를 그대로 사용하겠다는 뜻
)

st.title("🍚 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# ------------------------------------------------------------
# 3. 메뉴 이름과 그림 주소
# ------------------------------------------------------------
menu_list = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"),
]


# ------------------------------------------------------------
# 4. 모든 접속자가 함께 쓰는 서버 저장소 (하트 수 합계)
#    - 서버를 재시작하면 0으로 초기화돼요.
# ------------------------------------------------------------
@st.cache_resource
def get_store():
    return {"hearts": [0] * len(menu_list), "lock": threading.Lock()}


store = get_store()

# ------------------------------------------------------------
# 5. 브라우저 저장소 연결
#    - 이 브라우저에 저장된 투표 기록을 읽어 와요.
#    - 값이 없으면(아직 투표 안 함) None이에요.
# ------------------------------------------------------------
local_storage = LocalStorage()
saved_vote = local_storage.getItem("lunch_vote_1203")


def to_index(value):
    """저장된 값을 메뉴 번호(정수)로 바꿔요. 못 바꾸면 None."""
    try:
        number = int(value)
        if 0 <= number < len(menu_list):
            return number
    except (TypeError, ValueError):
        pass
    return None


# 이번 접속에서 방금 투표했다면 session_state 값을 우선 사용해요.
my_vote = st.session_state.get("my_vote", to_index(saved_vote))


# ------------------------------------------------------------
# 6. 버튼을 눌렀을 때 실행되는 함수
# ------------------------------------------------------------
def add_heart(index):
    if st.session_state.get("my_vote") is not None:
        return  # 이미 투표했으면 아무것도 하지 않아요
    with store["lock"]:
        store["hearts"][index] += 1
    st.session_state["my_vote"] = index
    # 브라우저에도 기록해서 새로고침해도 기억하게 해요.
    local_storage.setItem("lunch_vote_1203", index, key="save_vote")


# ------------------------------------------------------------
# 7. 화면 보여주기
# ------------------------------------------------------------
if my_vote is None:
    st.info("가장 맛있어 보이는 메뉴에 하트를 눌러 주세요. 투표는 한 번만 할 수 있어요!")
else:
    st.success(f"투표 완료! 내가 고른 메뉴: 💖 {menu_list[my_vote][0]}")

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
            disabled=(my_vote is not None),  # 투표했으면 버튼 비활성화
        )
