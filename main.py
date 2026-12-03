import streamlit as st
st.title("홍태경")
st.write("안녕하세요")


import streamlit as st

# =====================================
# 1. 페이지 기본 설정
# =====================================
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# =====================================
# 2. 앱 제목
# =====================================
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write(
    "오늘의 급식 메뉴를 확인하고 "
    "맛있는 메뉴에 하트를 눌러 주세요!"
)

st.divider()

# =====================================
# 3. 메뉴 이름과 사진 주소
# =====================================
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# =====================================
# 4. 메뉴별 하트 수 초기화
# =====================================
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu["name"]: 0 for menu in menus
    }

# =====================================
# 5. 오늘의 급식 메뉴 표시
# =====================================
st.markdown("### 🍽️ 오늘의 급식")

for i, menu in enumerate(menus):

    # 메뉴 사진, 메뉴 이름, 하트 버튼을 배치할 공간
    col1, col2, col3 = st.columns([1, 3, 1])

    # 왼쪽: 메뉴 사진
    with col1:
        st.image(
            menu["image"],
            width=85
        )

    # 가운데: 메뉴 이름
    with col2:
        st.write("")
        st.markdown(f"**{menu['name']}**")

    # 오른쪽: 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 버튼을 누르면 해당 메뉴의 하트 수 1 증가
            st.session_state.hearts[menu["name"]] += 1
            st.rerun()

    st.divider()

# =====================================
# 6. 전체 하트 수 표시
# =====================================
total_hearts = sum(st.session_state.hearts.values())

st.markdown("### 💕 급식 인기 현황")

st.metric(
    "모든 메뉴가 받은 하트 수",
    f"❤️ {total_hearts}"
)

# =====================================
# 7. 가장 인기 있는 메뉴 표시
# =====================================
max_hearts = max(st.session_state.hearts.values())

if max_hearts > 0:

    # 가장 많은 하트를 받은 메뉴 찾기
    popular_menus = [
        menu["name"]
        for menu in menus
        if st.session_state.hearts[menu["name"]] == max_hearts
    ]

    st.success(
        f"🏆 현재 인기 메뉴: {', '.join(popular_menus)} "
        f"({max_hearts} 하트)"
    )

else:
    st.info(
        "아직 하트를 받은 메뉴가 없어요. "
        "마음에 드는 메뉴에 하트를 눌러 보세요! 💗"
    )

# =====================================
# 8. 하단 문구
# =====================================
st.divider()

st.caption("💗 두근두근 급식실 | 오늘도 맛있는 점심!")
