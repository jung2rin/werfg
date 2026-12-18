
import streamlit as st
import random

st.set_page_config(
    page_title="wdgres gogo poketmon!",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------
# MBTI별 포켓몬 및 직업 데이터
# -----------------------------
DATA = {
    "INTJ": {
        "pokemon": "뮤츠",
        "pokemon_id": 150,
        "tagline": "전략적으로 미래를 설계하는 분석가",
        "description": "뛰어난 지능과 분석력을 바탕으로 목표를 향해 나아가는 포켓몬.",
        "connection": "INTJ는 장기적인 계획과 논리적 분석을 중시한다는 점에서 뮤츠와 연결했어.",
        "careers": [
            ("의과학 연구원", "질병의 원인을 분석하고 새로운 치료법을 연구하는 직업.", "🔬"),
            ("데이터 과학자", "데이터에서 의미 있는 패턴을 찾아 문제를 해결하는 직업.", "📊"),
            ("전략 기획자", "조직의 장기적인 목표와 실행 전략을 설계하는 직업.", "♟️")
        ]
    },
    "INTP": {
        "pokemon": "메타그로스",
        "pokemon_id": 376,
        "tagline": "세상의 원리를 탐구하는 사색가",
        "description": "여러 뇌가 결합된 듯한 높은 지능을 지닌 포켓몬.",
        "connection": "INTP의 논리적 사고와 호기심, 복잡한 원리를 탐구하는 성향을 반영했어.",
        "careers": [
            ("물리학자", "자연 현상의 근본적인 원리를 탐구하는 직업.", "🌌"),
            ("AI 연구원", "인공지능의 원리와 새로운 알고리즘을 연구하는 직업.", "🤖"),
            ("수학 연구원", "수학적 구조와 논리를 연구하는 직업.", "➗")
        ]
    },
    "ENTJ": {
        "pokemon": "보만다",
        "pokemon_id": 373,
        "tagline": "목표를 향해 도전하는 지휘관",
        "description": "하늘을 자유롭게 날며 강한 추진력을 보여주는 포켓몬.",
        "connection": "ENTJ의 목표 지향성과 추진력, 주도적인 성향을 반영했어.",
        "careers": [
            ("기업 경영자", "조직의 목표를 설정하고 구성원을 이끄는 직업.", "🏢"),
            ("프로젝트 매니저", "프로젝트의 일정과 자원을 관리하는 직업.", "📋"),
            ("의료기관 관리자", "의료기관의 운영과 조직 관리를 담당하는 직업.", "🏥")
        ]
    },
    "ENTP": {
        "pokemon": "팬텀",
        "pokemon_id": 94,
        "tagline": "새로운 가능성을 찾아내는 발명가",
        "description": "예측하기 어려운 행동과 독특한 능력을 가진 포켓몬.",
        "connection": "ENTP의 창의성과 새로운 아이디어를 탐색하는 성향을 반영했어.",
        "careers": [
            ("창업가", "새로운 아이디어를 사업으로 발전시키는 직업.", "💡"),
            ("제품 개발자", "새로운 제품과 서비스를 기획하고 개발하는 직업.", "🛠️"),
            ("과학 커뮤니케이터", "과학 지식을 대중에게 쉽고 흥미롭게 전달하는 직업.", "🎤")
        ]
    },
    "INFJ": {
        "pokemon": "가디안",
        "pokemon_id": 282,
        "tagline": "타인을 이해하고 돕는 통찰가",
        "description": "소중한 사람을 지키기 위해 강한 힘을 발휘하는 포켓몬.",
        "connection": "INFJ의 깊은 통찰력과 타인을 이해하려는 성향을 반영했어.",
        "careers": [
            ("상담 심리 전문가", "사람들의 심리적 어려움을 이해하고 지원하는 직업.", "🧠"),
            ("의료 연구원", "질병과 인체의 작동 원리를 연구하는 직업.", "🧬"),
            ("사회복지사", "도움이 필요한 사람들의 생활과 복지를 지원하는 직업.", "🤝")
        ]
    },
    "INFP": {
        "pokemon": "세레비",
        "pokemon_id": 251,
        "tagline": "자신만의 가치를 지키는 이상가",
        "description": "숲과 자연을 지키는 신비로운 포켓몬.",
        "connection": "INFP의 이상과 가치관, 상상력을 중시하는 성향을 반영했어.",
        "careers": [
            ("작가", "자신의 생각과 상상력을 글로 표현하는 직업.", "✍️"),
            ("생명과학 연구원", "생명 현상과 생물의 원리를 탐구하는 직업.", "🧫"),
            ("UX 디자이너", "사용자의 경험을 이해하고 더 나은 서비스를 설계하는 직업.", "🎨")
        ]
    },
    "ENFJ": {
        "pokemon": "루카리오",
        "pokemon_id": 448,
        "tagline": "사람들을 이끄는 따뜻한 지도자",
        "description": "상대의 기운을 감지하고 동료와 협력하는 포켓몬.",
        "connection": "ENFJ의 공감 능력과 협력, 사람들을 이끄는 성향을 반영했어.",
        "careers": [
            ("교사", "학생들의 학습과 성장을 돕는 직업.", "📚"),
            ("의료 전문가", "환자의 건강을 관리하고 치료를 돕는 직업.", "🩺"),
            ("조직 컨설턴트", "조직의 문제를 분석하고 개선을 지원하는 직업.", "🤝")
        ]
    },
    "ENFP": {
        "pokemon": "피카츄",
        "pokemon_id": 25,
        "tagline": "가능성을 발견하는 열정적인 탐험가",
        "description": "호기심이 많고 동료들과 활발하게 교류하는 포켓몬.",
        "connection": "ENFP의 활발한 에너지와 호기심, 새로운 경험을 즐기는 성향을 반영했어.",
        "careers": [
            ("콘텐츠 기획자", "새로운 콘텐츠와 이야기를 기획하는 직업.", "🎬"),
            ("광고 기획자", "사람들의 관심을 끄는 창의적인 광고를 만드는 직업.", "📢"),
            ("교육 기획자", "새로운 교육 프로그램과 학습 경험을 설계하는 직업.", "💡")
        ]
    },
    "ISTJ": {
        "pokemon": "강철톤",
        "pokemon_id": 208,
        "tagline": "원칙을 지키며 묵묵히 나아가는 관리자",
        "description": "단단한 몸과 강한 내구성을 지닌 포켓몬.",
        "connection": "ISTJ의 책임감과 체계적인 업무 처리 방식을 반영했어.",
        "careers": [
            ("회계사", "기업과 개인의 재무 정보를 검토하고 관리하는 직업.", "🧾"),
            ("임상병리사", "검체를 분석해 질병 진단에 필요한 정보를 제공하는 직업.", "🧪"),
            ("품질관리 전문가", "제품과 서비스가 기준에 맞는지 확인하는 직업.", "🔍")
        ]
    },
    "ISFJ": {
        "pokemon": "해피너스",
        "pokemon_id": 242,
        "tagline": "세심하게 주변을 돌보는 수호자",
        "description": "다른 포켓몬을 돌보고 치유하는 데 능숙한 포켓몬.",
        "connection": "ISFJ의 배려심과 세심함, 책임감을 반영했어.",
        "careers": [
            ("간호사", "환자의 회복과 건강 관리를 돕는 직업.", "💉"),
            ("보건 연구원", "질병 예방과 공중보건 문제를 연구하는 직업.", "🏥"),
            ("특수교사", "학생의 다양한 교육적 필요에 맞춰 교육하는 직업.", "📖")
        ]
    },
    "ESTJ": {
        "pokemon": "괴력몬",
        "pokemon_id": 68,
        "tagline": "체계적으로 목표를 실행하는 실천가",
        "description": "강한 힘과 실행력을 가진 포켓몬.",
        "connection": "ESTJ의 조직력과 책임감, 실질적인 문제 해결 성향을 반영했어.",
        "careers": [
            ("경영 관리자", "조직의 업무와 인력을 효율적으로 관리하는 직업.", "🏢"),
            ("공공기관 행정가", "공공서비스와 행정 업무를 담당하는 직업.", "🏛️"),
            ("병원 운영 관리자", "병원의 운영과 자원을 관리하는 직업.", "📋")
        ]
    },
    "ESFJ": {
        "pokemon": "푸린",
        "pokemon_id": 39,
        "tagline": "조화로운 관계를 만드는 협력가",
        "description": "노래를 통해 주변과 교류하는 포켓몬.",
        "connection": "ESFJ의 친화력과 공동체 의식, 타인을 배려하는 성향을 반영했어.",
        "careers": [
            ("의료 코디네이터", "환자와 의료진 사이의 진료 과정을 지원하는 직업.", "🏥"),
            ("인사 담당자", "조직 구성원의 채용과 성장을 지원하는 직업.", "👥"),
            ("사회복지사", "지역사회와 취약계층을 지원하는 직업.", "🤝")
        ]
    },
    "ISTP": {
        "pokemon": "핫삼",
        "pokemon_id": 212,
        "tagline": "문제를 직접 해결하는 기술자",
        "description": "정확한 움직임과 강한 신체 능력을 지닌 포켓몬.",
        "connection": "ISTP의 실용적인 사고와 관찰력, 문제 해결 능력을 반영했어.",
        "careers": [
            ("로봇공학자", "로봇의 구조와 제어 시스템을 설계하는 직업.", "🤖"),
            ("응급구조사", "응급 상황에서 환자의 초기 대응과 이송을 담당하는 직업.", "🚑"),
            ("기계공학자", "기계 장치와 시스템을 설계하고 개발하는 직업.", "⚙️")
        ]
    },
    "ISFP": {
        "pokemon": "님피아",
        "pokemon_id": 700,
        "tagline": "감각과 감성을 소중히 여기는 예술가",
        "description": "감각적인 리본을 활용해 주변과 교감하는 포켓몬.",
        "connection": "ISFP의 감수성과 유연함, 자신만의 표현 방식을 반영했어.",
        "careers": [
            ("시각 디자이너", "이미지와 시각 요소를 활용해 정보를 전달하는 직업.", "🎨"),
            ("음악가", "소리와 리듬으로 자신만의 작품을 만드는 직업.", "🎵"),
            ("미술 치료사", "미술 활동을 활용해 정서적 표현과 회복을 돕는 직업.", "🖌️")
        ]
    },
    "ESTP": {
        "pokemon": "리자몽",
        "pokemon_id": 6,
        "tagline": "현장에서 기회를 잡는 모험가",
        "description": "강한 추진력과 행동력을 가진 포켓몬.",
        "connection": "ESTP의 현실 감각과 도전 정신, 즉각적인 실행력을 반영했어.",
        "careers": [
            ("스포츠 과학자", "운동 능력과 신체 반응을 과학적으로 연구하는 직업.", "🏃"),
            ("현장 연구원", "실제 현장에서 자료를 수집하고 연구하는 직업.", "🔬"),
            ("응급의학 전문가", "응급 환자의 상태를 신속하게 판단하고 치료하는 직업.", "🚨")
        ]
    },
    "ESFP": {
        "pokemon": "마릴",
        "pokemon_id": 183,
        "tagline": "즐거움과 에너지를 나누는 연예인",
        "description": "밝고 활발한 에너지로 주변과 어울리는 포켓몬.",
        "connection": "ESFP의 사교성과 표현력, 현재의 경험을 즐기는 성향을 반영했어.",
        "careers": [
            ("공연 기획자", "공연과 행사를 기획하고 운영하는 직업.", "🎤"),
            ("방송인", "대중에게 정보와 즐거움을 전달하는 직업.", "📺"),
            ("스포츠 지도자", "사람들의 운동과 스포츠 활동을 지도하는 직업.", "⚽")
        ]
    }
}

# -----------------------------
# 디자인
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Nanum+Gothic:wght@400;700;800&display=swap');

.stApp {
    background-color: #171b2e;
    color: #fff4c7;
    font-family: 'Nanum Gothic', sans-serif;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.pixel-title {
    font-family: 'Press Start 2P', cursive;
    color: #ffdc62;
    text-align: center;
    line-height: 1.8;
    text-shadow: 4px 4px #9d4edd;
}

.subtitle {
    text-align: center;
    color: #c6d0ff;
    font-size: 18px;
    margin-bottom: 30px;
}

.pixel-card {
    background: #252c48;
    border: 4px solid #ffdc62;
    box-shadow: 7px 7px #9d4edd;
    padding: 24px;
    margin: 12px 0;
    border-radius: 4px;
}

.pixel-button button {
    background: #ffdc62 !important;
    color: #171b2e !important;
    border: 3px solid #fff4c7 !important;
    border-radius: 0 !important;
    font-weight: 800 !important;
}

.pixel-button button:hover {
    background: #ffad5a !important;
    color: #171b2e !important;
}

h1, h2, h3 {
    color: #ffdc62 !important;
}

p {
    line-height: 1.8;
}

div[data-testid="stImage"] img {
    image-rendering: pixelated;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# 상태 관리
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_mbti" not in st.session_state:
    st.session_state.selected_mbti = None

def go_home():
    st.session_state.page = "home"
    st.session_state.selected_mbti = None

def show_selection():
    st.session_state.page = "selection"

def show_result(mbti):
    st.session_state.selected_mbti = mbti
    st.session_state.page = "result"

# -----------------------------
# 메인 화면
# -----------------------------
if st.session_state.page == "home":

    st.markdown(
        '<h1 class="pixel-title">WDGRES GOGO<br>POKETMON!</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">YOUR PERSONAL POKEMON ADVENTURE BEGINS!</p>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # 피카츄 이미지
    pikachu_url = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/25.png"

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image(pikachu_url, width=330)

        st.markdown(
            "<h3 style='text-align:center;'>⚡ PIKACHU ⚡</h3>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;'>피카츄의 코를 눌러 모험을 시작하세요!</p>",
            unsafe_allow_html=True
        )

        st.markdown('<div class="pixel-button">', unsafe_allow_html=True)
        if st.button("⚡ START ⚡", use_container_width=True):
            show_selection()
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown(
            "<p style='text-align:center; color:#ffdc62;'>▼ MBTI ADVENTURE ▼</p>",
            unsafe_allow_html=True
        )

# -----------------------------
# MBTI 선택 화면
# -----------------------------
elif st.session_state.page == "selection":

    st.markdown(
        '<h1 class="pixel-title">SELECT YOUR MBTI</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">당신의 성격 유형을 선택하세요!</p>',
        unsafe_allow_html=True
    )

    mbti_list = list(DATA.keys())

    for i in range(0, 16, 4):
        cols = st.columns(4)

        for j, mbti in enumerate(mbti_list[i:i+4]):
            with cols[j]:
                st.markdown('<div class="pixel-button">', unsafe_allow_html=True)
                if st.button(mbti, key=f"mbti_{mbti}", use_container_width=True):
                    show_result(mbti)
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("← BACK TO HOME"):
        go_home()
        st.rerun()

# -----------------------------
# 결과 화면
# -----------------------------
elif st.session_state.page == "result":

    mbti = st.session_state.selected_mbti
    result = DATA[mbti]

    st.markdown(
        f'<h1 class="pixel-title">{mbti}</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<p class="subtitle">{result["tagline"]}</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    # 포켓몬 정보
    st.markdown("## ⚡ YOUR POKEMON")

    left, right = st.columns([1, 1.5])

    pokemon_url = (
        "https://raw.githubusercontent.com/PokeAPI/sprites/master/"
        f"sprites/pokemon/other/official-artwork/{result['pokemon_id']}.png"
    )

    with left:
        st.image(pokemon_url, use_container_width=True)

    with right:
        st.markdown(
            f'<div class="pixel-card">'
            f'<h2>{result["pokemon"]}</h2>'
            f'<p>{result["description"]}</p>'
            f'<hr>'
            f'<h3>WHY THIS POKEMON?</h3>'
            f'<p>{result["connection"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )

    st.markdown("---")

    # 직업 추천
    st.markdown("## 🎮 RECOMMENDED CAREERS")
    st.markdown(
        "당신의 성향과 연결해 볼 수 있는 직업 세 가지야."
    )

    career_cols = st.columns(3)

    for i, career in enumerate(result["careers"]):
        name, description, emoji = career

        with career_cols[i]:
            st.markdown(
                f'<div class="pixel-card" style="min-height:250px;">'
                f'<h2 style="text-align:center;">{emoji}</h2>'
                f'<h3 style="text-align:center;">{name}</h3>'
                f'<p>{description}</p>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown("---")

    st.markdown(
        "<p style='text-align:center;'>"
        "THIS IS YOUR POKEMON WORLD!"
        "</p>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("← 다른 MBTI 선택", use_container_width=True):
            st.session_state.page = "selection"
            st.rerun()

    with col2:
        if st.button("🏠 처음으로", use_container_width=True):
            go_home()
            st.rerun()

    st.caption(
        "※ MBTI와 직업의 연결은 재미와 진로 탐색을 위한 참고 자료이며, "
        "실제 적성이나 직업 적합성을 확정하는 기준은 아닙니다."
    )
