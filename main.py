import streamlit as st
st.title("홍태경의 첫 웹앱")
st.write("안녕하세요")


import streamlit as st

# =====================================
# 1. 페이지 기본 설정
# =====================================
st.set_page_config(
    page_title="급식 투표함",
    page_icon="👑",
    layout="centered"
)

# =====================================
# 2. 제목
# =====================================
st.title("👑 급식 투표함")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write(
    "오늘의 급식 메뉴를 확인하고 "
    "마음에 드는 메뉴에 투표해 주세요! 💗"
)

st.divider()

# =====================================
# 3. 메뉴와 사진 주소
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
# 4. 투표 데이터 초기화
# =====================================
if "likes" not in st.session_state:
    st.session_state.likes = {
        menu["name"]: 0 for menu in menus
    }

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu["name"]: 0 for menu in menus
    }

# 버튼을 눌렀을 때 보여 줄 효과
if "effect" not in st.session_state:
    st.session_state.effect = None

# =====================================
# 5. 좋아요 1위 메뉴 찾기
# =====================================
max_likes = max(st.session_state.likes.values())

# 좋아요를 1개 이상 받은 메뉴 중 1위 찾기
if max_likes > 0:
    first_menus = [
        menu["name"]
        for menu in menus
        if st.session_state.likes[menu["name"]] == max_likes
    ]
else:
    first_menus = []

# =====================================
# 6. 메뉴 정렬
# =====================================
# 싫어요가 적은 메뉴가 위로,
# 좋아요가 많은 메뉴가 위로 오도록 정렬합니다.
sorted_menus = sorted(
    enumerate(menus),
    key=lambda item: (
        st.session_state.dislikes[item[1]["name"]],
        -st.session_state.likes[item[1]["name"]],
        item[0]
    )
)

# =====================================
# 7. 버튼 효과 표시
# =====================================
if st.session_state.effect == "like":
    st.balloons()
    st.success("🎉 좋아요 감사합니다! 맛있는 급식 메뉴예요!")

elif st.session_state.effect == "dislike":
    st.snow()
    st.warning("😢 아쉬워요! 다음에는 더 맛있는 메뉴가 나오길!")

# =====================================
# 8. 급식 메뉴 표시
# =====================================
st.markdown("### 🍽️ 오늘의 급식")

for original_index, menu in sorted_menus:

    name = menu["name"]

    # 1위 메뉴에는 왕관 표시
    if name in first_menus:
        display_name = f"👑 {name}"
    else:
        display_name = name

    col1, col2, col3, col4 = st.columns(
        [1.2, 2.8, 1.5, 1.5]
    )

    # 메뉴 사진
    with col1:
        st.image(
            menu["image"],
            width=75
        )

    # 메뉴 이름
    with col2:
        st.write("")
        st.markdown(f"**{display_name}**")

    # 좋아요 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.likes[name]}",
            key=f"like_{original_index}",
            use_container_width=True
        ):
            st.session_state.likes[name] += 1
            st.session_state.effect = "like"
            st.rerun()

    # 싫어요 버튼
    with col4:
        if st.button(
            f"😣 {st.session_state.dislikes[name]}",
            key=f"dislike_{original_index}",
            use_container_width=True
        ):
            st.session_state.dislikes[name] += 1
            st.session_state.effect = "dislike"
            st.rerun()

    st.divider()

# =====================================
# 9. 전체 투표 통계
# =====================================
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())

st.markdown("### 📊 급식 투표 통계")

col1, col2 = st.columns(2)

with col1:
    st.metric("❤️ 전체 좋아요", total_likes)

with col2:
    st.metric("😣 전체 싫어요", total_dislikes)

st.divider()

# =====================================
# 10. 좋아하는 메뉴 통계
# =====================================
st.markdown("### 🏆 가장 좋아하는 메뉴")

if max_likes > 0:
    for name in first_menus:
        st.success(
            f"👑 {name} - 좋아요 {max_likes}개"
        )
else:
    st.info("아직 좋아요를 받은 메뉴가 없어요!")

# =====================================
# 11. 싫어하는 메뉴 통계
# =====================================
st.markdown("### 😢 가장 싫어하는 메뉴")

max_dislikes = max(st.session_state.dislikes.values())

if max_dislikes > 0:
    disliked_menus = [
        menu["name"]
        for menu in menus
        if st.session_state.dislikes[menu["name"]] == max_dislikes
    ]

    for name in disliked_menus:
        st.warning(
            f"😣 {name} - 싫어요 {max_dislikes}개"
        )
else:
    st.info("아직 싫어요를 받은 메뉴가 없어요!")

st.divider()

# =====================================
# 12. 메뉴별 투표 결과
# =====================================
st.markdown("### 📋 메뉴별 투표 결과")

for menu in menus:
    name = menu["name"]

    st.write(
        f"**{name}**  "
        f"❤️ {st.session_state.likes[name]}  "
        f"😣 {st.session_state.dislikes[name]}"
    )

# =====================================
# 13. 하단 문구
# =====================================
st.divider()

st.markdown(
    "<div style='text-align:center;'>"
    "<h3>💗 오늘의 급식, 여러분의 선택은?</h3>"
    "<p>맛있는 급식을 함께 만들어 가요! 👑</p>"
    "</div>",
    unsafe_allow_html=True
)

