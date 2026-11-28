import streamlit as st
import random

# 페이지 기본 설정
st.set_page_config(
    page_title="가위바위보 챌린지",
    page_icon="✊",
    layout="centered"
)

# 단색 두들링 SVG 아이콘 정의 (가위, 바위, 보)
DOODLE_ICONS = {
    "가위": """
    <svg viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: 100%;">
        <path d="M36 52L68 18C71 15 76 17 75 21L52 57" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M46 57L76 37C79 35 82 39 79 42L53 63" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M27 52C23 48 27 42 32 45L54 58C60 62 61 71 56 77L48 85C43 89 35 88 30 83L21 74C18 71 19 66 23 64L32 60" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M35 67L44 75" stroke="#22252A" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M16 32C19 28 24 28 27 31" stroke="#22252A" stroke-width="3" stroke-linecap="round"/>
    </svg>
    """,
    "바위": """
    <svg viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: 100%;">
        <path d="M28 54V32C28 27 36 27 36 32V48" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M36 48V25C36 20 45 20 45 25V48" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M45 48V27C45 22 54 22 54 27V49" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M54 49V32C54 27 62 27 62 32V55" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M62 46C68 45 73 49 73 56C73 71 62 82 47 82C33 82 23 72 23 58C23 53 25 49 28 47" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M35 61C41 58 49 58 55 62" stroke="#22252A" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M38 69C43 67 48 67 52 70" stroke="#22252A" stroke-width="3.5" stroke-linecap="round"/>
    </svg>
    """,
    "보": """
    <svg viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: 100%;">
        <path d="M31 53V26C31 21 39 21 39 26V48" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M39 48V20C39 15 48 15 48 20V48" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M48 48V23C48 18 57 18 57 23V50" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M57 50V30C57 25 65 25 65 30V58" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M21 56L28 48C31 45 35 49 32 53L26 62C23 67 25 75 31 80C36 84 44 85 52 84C61 82 67 74 67 63V56" stroke="#22252A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M39 62C44 60 50 60 55 63" stroke="#22252A" stroke-width="3" stroke-linecap="round"/>
    </svg>
    """
}

# 커스텀 스타일 (단색 두들링 카드 및 버튼 UI)
st.markdown("""
<style>
    .doodle-preview-card {
        background-color: #FFFFFF;
        border: 2px solid #22252A;
        border-radius: 16px;
        padding: 14px 10px 10px 10px;
        text-align: center;
        box-shadow: 3px 3px 0px #22252A;
        margin-bottom: 8px;
    }
    .doodle-svg-box {
        width: 68px;
        height: 68px;
        margin: 0 auto 6px auto;
    }
    .doodle-label {
        font-size: 15px;
        font-weight: 700;
        color: #22252A;
    }
    .choice-box {
        background-color: #FFFFFF;
        border-radius: 18px;
        padding: 20px 16px;
        text-align: center;
        border: 2.5px solid #22252A;
        box-shadow: 4px 4px 0px #22252A;
        margin-bottom: 12px;
    }
    .doodle-result-box {
        width: 88px;
        height: 88px;
        margin: 8px auto;
    }
    .player-label {
        font-size: 16px;
        font-weight: 700;
        color: #555962;
        margin-bottom: 4px;
    }
    .choice-name {
        font-size: 22px;
        font-weight: 800;
        color: #22252A;
        margin-top: 6px;
    }
    .vs-text {
        font-size: 30px;
        font-weight: 900;
        text-align: center;
        padding-top: 62px;
        color: #22252A;
        letter-spacing: 2px;
    }
</style>
""", unsafe_allow_html=True)

# 세션 상태 초기화 (전적 및 최근 결과 저장)
if "wins" not in st.session_state:
    st.session_state.wins = 0
if "losses" not in st.session_state:
    st.session_state.losses = 0
if "draws" not in st.session_state:
    st.session_state.draws = 0
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None

CHOICES = ["가위", "바위", "보"]

def play_game(user_choice: str):
    computer_choice = random.choice(CHOICES)
    
    # 승패 판정 로직
    if user_choice == computer_choice:
        outcome = "draw"
        st.session_state.draws += 1
        st.session_state.streak = 0
    elif (
        (user_choice == "가위" and computer_choice == "보") or
        (user_choice == "바위" and computer_choice == "가위") or
        (user_choice == "보" and computer_choice == "바위")
    ):
        outcome = "win"
        st.session_state.wins += 1
        st.session_state.streak += 1
    else:
        outcome = "lose"
        st.session_state.losses += 1
        st.session_state.streak = 0
        
    st.session_state.last_result = {
        "user": user_choice,
        "computer": computer_choice,
        "outcome": outcome
    }

def reset_score():
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.draws = 0
    st.session_state.streak = 0
    st.session_state.last_result = None

# 1. 화면 상단 제목
st.title("✊ 가위바위보 챌린지")
st.write("단색 두들링 아이콘으로 즐기는 컴퓨터와의 한판 승부! 원하는 선택지 버튼을 눌러 보세요.")

# 전적 대시보드
st.divider()
score_col1, score_col2, score_col3, score_col4 = st.columns(4)
score_col1.metric("🏆 승리", f"{st.session_state.wins}회")
score_col2.metric("😢 패배", f"{st.session_state.losses}회")
score_col3.metric("🤝 무승부", f"{st.session_state.draws}회")
score_col4.metric("🔥 연승", f"{st.session_state.streak}연승")
st.divider()

# 2. 단색 두들링 아이콘 카드 + 사용자 선택 버튼
st.subheader("✏️ 무엇을 낼까요?")
btn_col1, btn_col2, btn_col3 = st.columns(3)

for col, choice in zip([btn_col1, btn_col2, btn_col3], CHOICES):
    with col:
        st.markdown(f"""
        <div class="doodle-preview-card">
            <div class="doodle-svg-box">{DOODLE_ICONS[choice]}</div>
            <div class="doodle-label">{choice}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"{choice} 내기", key=f"btn_{choice}", use_container_width=True, type="primary"):
            play_game(choice)

# 3. 대결 결과 표시
if st.session_state.last_result:
    res = st.session_state.last_result
    user_choice = res["user"]
    comp_choice = res["computer"]
    outcome = res["outcome"]

    st.write("")
    st.subheader("⚔️ 대결 결과")

    res_col1, res_col2, res_col3 = st.columns([2, 1, 2])
    
    with res_col1:
        st.markdown(f"""
        <div class="choice-box">
            <div class="player-label">나 (Player)</div>
            <div class="doodle-result-box">{DOODLE_ICONS[user_choice]}</div>
            <div class="choice-name">{user_choice}</div>
        </div>
        """, unsafe_allow_html=True)

    with res_col2:
        st.markdown('<div class="vs-text">VS</div>', unsafe_allow_html=True)

    with res_col3:
        st.markdown(f"""
        <div class="choice-box">
            <div class="player-label">컴퓨터 (AI)</div>
            <div class="doodle-result-box">{DOODLE_ICONS[comp_choice]}</div>
            <div class="choice-name">{comp_choice}</div>
        </div>
        """, unsafe_allow_html=True)

    # 승패 메시지 출력
    if outcome == "win":
        if st.session_state.streak >= 3:
            st.balloons()
            st.success(f"🎉 대단해요! **{st.session_state.streak}연승** 달성! 컴퓨터를 완벽하게 이겼습니다! 🏆")
        else:
            st.success("🎉 **승리!** 컴퓨터를 이겼어요! 다음 판도 도전해 보세요! 👍")
    elif outcome == "lose":
        st.error("💥 **패배!** 아쉽네요, 컴퓨터가 이겼어요. 다시 복수해 볼까요? 💪")
    else:
        st.info("🤝 **무승부!** 통했네요! 둘 다 같은 것을 냈어요. 다시 한 번! 🔄")

    # 전적 초기화 버튼
    st.write("")
    if st.button("🔄 전적 초기화", use_container_width=True):
        reset_score()
        st.rerun()
else:
    st.info("💡 위에서 **가위 내기**, **바위 내기**, **보 내기** 버튼을 누르면 바로 게임이 시작됩니다!")
