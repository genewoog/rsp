import streamlit as st
import random

# 페이지 기본 설정
st.set_page_config(
    page_title="가위바위보 챌린지",
    page_icon="✊",
    layout="centered"
)

# 커스텀 스타일 (깔끔하고 재미있는 카드 UI)
st.markdown("""
<style>
    .choice-box {
        background-color: #f0f2f6;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        border: 2px solid #e0e4eb;
        margin-bottom: 10px;
    }
    .emoji-large {
        font-size: 70px;
        line-height: 1.2;
    }
    .player-label {
        font-size: 18px;
        font-weight: bold;
        color: #31333F;
        margin-bottom: 5px;
    }
    .choice-name {
        font-size: 22px;
        font-weight: bold;
        color: #1f77b4;
        margin-top: 5px;
    }
    .vs-text {
        font-size: 32px;
        font-weight: 900;
        text-align: center;
        padding-top: 55px;
        color: #ff4b4b;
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

# 선택지 데이터 정의
CHOICES = {
    "가위": "✌️",
    "바위": "✊",
    "보": "🖐️"
}

def play_game(user_choice: str):
    computer_choice = random.choice(list(CHOICES.keys()))
    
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
st.write("컴퓨터와의 한판 승부! 아래 버튼 중 하나를 선택해 보세요.")

# 전적 대시보드
st.divider()
score_col1, score_col2, score_col3, score_col4 = st.columns(4)
score_col1.metric("🏆 승리", f"{st.session_state.wins}회")
score_col2.metric("😢 패배", f"{st.session_state.losses}회")
score_col3.metric("🤝 무승부", f"{st.session_state.draws}회")
score_col4.metric("🔥 연승", f"{st.session_state.streak}연승")
st.divider()

# 2. 사용자 선택 버튼
st.subheader("👇 무엇을 낼까요?")
btn_col1, btn_col2, btn_col3 = st.columns(3)

with btn_col1:
    if st.button("✌️ 가위", use_container_width=True, type="primary"):
        play_game("가위")
with btn_col2:
    if st.button("✊ 바위", use_container_width=True, type="primary"):
        play_game("바위")
with btn_col3:
    if st.button("🖐️ 보", use_container_width=True, type="primary"):
        play_game("보")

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
            <div class="emoji-large">{CHOICES[user_choice]}</div>
            <div class="choice-name">{user_choice}</div>
        </div>
        """, unsafe_allow_html=True)

    with res_col2:
        st.markdown('<div class="vs-text">VS</div>', unsafe_allow_html=True)

    with res_col3:
        st.markdown(f"""
        <div class="choice-box">
            <div class="player-label">컴퓨터 (AI)</div>
            <div class="emoji-large">{CHOICES[comp_choice]}</div>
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
    st.info("💡 위에서 **가위**, **바위**, **보** 버튼을 누르면 바로 게임이 시작됩니다!")
