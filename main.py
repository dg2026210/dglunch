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
