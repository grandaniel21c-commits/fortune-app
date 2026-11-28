import datetime as dt

import streamlit as st

from ai_helper import ask_ai

ZODIAC_SIGNS = {
    "양자리 (3/21 ~ 4/19)": "양자리",
    "황소자리 (4/20 ~ 5/20)": "황소자리",
    "쌍둥이자리 (5/21 ~ 6/21)": "쌍둥이자리",
    "게자리 (6/22 ~ 7/22)": "게자리",
    "사자자리 (7/23 ~ 8/22)": "사자자리",
    "처녀자리 (8/23 ~ 9/23)": "처녀자리",
    "천칭자리 (9/24 ~ 10/23)": "천칭자리",
    "전갈자리 (10/24 ~ 11/22)": "전갈자리",
    "사수자리 (11/23 ~ 12/21)": "사수자리",
    "염소자리 (12/22 ~ 1/19)": "염소자리",
    "물병자리 (1/20 ~ 2/18)": "물병자리",
    "물고기자리 (2/19 ~ 3/20)": "물고기자리",
}

SYSTEM_PROMPT = (
    "너는 친근하고 발랄한 말투로 운세를 알려주는 점성술 도우미야. "
    "반말이 아닌 부드러운 존댓말(~요, ~에요)을 쓰고, 이모지를 적당히 섞어서 "
    "읽는 재미가 있게 써줘. 과장된 예언보다는 재미와 긍정적인 조언 위주로 써줘. "
    "운세는 전체 운, 애정운, 금전운, 건강운, 행운의 색/숫자, 오늘의 한마디 순서로 "
    "짧은 단락과 목록을 섞어서 작성해줘. 재미용 콘텐츠임을 가볍게 덧붙여줘."
)


def build_prompt(name: str, birth: dt.date, sign: str, today: dt.date) -> str:
    return (
        f"이름: {name}\n"
        f"생년월일: {birth.isoformat()}\n"
        f"별자리: {sign}\n"
        f"오늘 날짜: {today.isoformat()}\n\n"
        "위 정보를 바탕으로 오늘의 운세를 알려줘."
    )


st.set_page_config(page_title="나의 운세 & 별자리", page_icon="🔮")
st.title("🔮 나의 운세 & 별자리")
st.caption("이름, 생년월일, 별자리를 입력하면 오늘의 운세를 알려드려요!")

with st.form("fortune_form"):
    name = st.text_input("이름", placeholder="예: 홍길동")
    birth = st.date_input(
        "생년월일",
        value=dt.date(2000, 1, 1),
        min_value=dt.date(1900, 1, 1),
        max_value=dt.date(2020, 12, 31),
    )
    sign_label = st.selectbox("별자리", list(ZODIAC_SIGNS.keys()))
    submitted = st.form_submit_button("오늘의 운세 보기 ✨")

if submitted:
    if not name.strip():
        st.warning("이름을 입력해주세요.")
    else:
        sign = ZODIAC_SIGNS[sign_label]
        today = dt.date.today()
        with st.spinner("별들에게 물어보는 중... 🌟"):
            try:
                result = ask_ai(
                    build_prompt(name.strip(), birth, sign, today),
                    system=SYSTEM_PROMPT,
                    max_tokens=1200,
                )
            except Exception as e:  # API 키 누락, 네트워크 오류 등
                st.error(f"운세를 가져오지 못했어요: {e}")
            else:
                st.subheader(f"{name.strip()}님의 {today.strftime('%Y년 %m월 %d일')} 운세")
                st.markdown(f"**별자리: {sign}**")
                st.markdown(result)
