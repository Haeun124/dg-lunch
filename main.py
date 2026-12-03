import streamlit as st

# 1. 웹 페이지 기본 설정 (브라우저 탭에 표시될 제목과 아이콘)
st.set_page_config(
    page_title="만식당육晩食當肉",
    page_icon="🍚",
    layout="centered"
)

# 2. 앱 화면의 큰 제목 및 날짜 안내
st.title("만식당육晩食當肉")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘의 메뉴를 평가해 주세요! **好(좋아요)** 또는 **打(아쉬워요)** 버튼을 눌러 투표할 수 있습니다.")
st.divider()  # 화면 구분선 긋기

# 3. 점심 메뉴 리스트 정의
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 4. 투표 수를 저장할 공간(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 초기화되지 않도록 st.session_state에 값을 저장해야 합니다.
if "votes" not in st.session_state:
    st.session_state.votes = {}
    for menu in menu_list:
        # 각 메뉴별로 '호(good)'와 '타(bad)' 점수를 0으로 시작합니다.
        st.session_state.votes[menu] = {"good": 0, "bad": 0}

# 5. 메뉴를 한 줄씩 화면에 표시하고 버튼 만들기
for menu in menu_list:
    # 화면을 가로로 3등분(메뉴 이름 영역 3 : 好 버튼 영역 1 : 打 버튼 영역 1)으로 나눕니다.
    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        # 메뉴 이름을 굵은 글씨로 크게 보여줍니다.
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 저장된 '好' 개수를 가져옵니다.
        good_count = st.session_state.votes[menu]["good"]
        # 好 버튼을 만들고, 클릭하면 숫자를 1 증가시킵니다.
        # key 값은 버튼마다 고유해야 하므로 메뉴 이름을 조합해 만듭니다.
        if st.button(f"👍 好 ({good_count})", key=f"good_{menu}", use_container_width=True):
            st.session_state.votes[menu]["good"] += 1
            st.rerun()  # 바뀐 숫자를 화면에 즉시 반영하기 위해 새로고침합니다.

    with col3:
        # 현재 저장된 '打' 개수를 가져옵니다.
        bad_count = st.session_state.votes[menu]["bad"]
        # 打 버튼을 만들고, 클릭하면 숫자를 1 증가시킵니다.
        if st.button(f"👊 打 ({bad_count})", key=f"bad_{menu}", use_container_width=True):
            st.session_state.votes[menu]["bad"] += 1
            st.rerun()  # 바뀐 숫자를 화면에 즉시 반영하기 위해 새로고침합니다.

    # 메뉴 한 줄이 끝날 때마다 옅은 구분선을 넣어 보기 좋게 만듭니다.
    st.markdown("---")
