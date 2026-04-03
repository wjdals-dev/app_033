import streamlit as st

# 화면 중앙 정렬 및 기본 설정
st.set_page_config(page_title="모임 회비 관리 계산기")

# --- 🎨 디자인(CSS) 강제 적용 (마법의 구간) ---
st.markdown("""
    <style>
    /* 1. Submit 버튼 주황색으로 변경 */
    div.stButton > button[kind="primary"] {
        background-color: #ff7f0e !important;
        border-color: #ff7f0e !important;
        color: white !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #e67300 !important;
        border-color: #e67300 !important;
    }
    
    /* 2. Clear 버튼 색상을 연한 회색으로 맞추기 */
    div.stButton > button[kind="secondary"] {
        background-color: #f0f2f6 !important;
        border-color: transparent !important;
        color: #31333F !important;
    }
    div.stButton > button[kind="secondary"]:hover {
        background-color: #e0e2e6 !important;
    }
    
    /* 3. 모든 입력칸(총 금액, 인원 수, 팁, 결과창) 배경색을 '흰색'으로 강제 변경 */
    div[data-baseweb="input"], div[data-baseweb="base-input"] {
        background-color: white !important;
    }
    /* 비활성화된 결과창(오른쪽)도 회색으로 변하지 않고 흰색 유지 + 글자색 진하게 */
    input:disabled {
        background-color: white !important;
        -webkit-text-fill-color: #31333F !important; 
        color: #31333F !important;
    }

    /* 4. +, - 조절 버튼 배경색도 완벽하게 '흰색'으로 변경 */
    div[data-testid="stNumberInput"] button {
        background-color: white !important;
    }

    /* 5. 팁 비율 숫자칸과 리셋 버튼 완벽하게 딱 붙이기 */
    div[data-testid="stHorizontalBlock"]:has(> div:nth-child(3):last-child) {
        gap: 0px !important;
    }
    div[data-testid="stHorizontalBlock"]:has(> div:nth-child(3):last-child) > div:nth-child(2) div[data-baseweb="input"] {
        border-top-right-radius: 0px !important;
        border-bottom-right-radius: 0px !important;
    }
    div[data-testid="stHorizontalBlock"]:has(> div:nth-child(3):last-child) > div:nth-child(3) button {
        border-top-left-radius: 0px !important;
        border-bottom-left-radius: 0px !important;
        margin-left: -1px !important; 
        background-color: white !important;
    }

    /* 6. 슬라이더 위 빨간 숫자 완벽 제거 */
    [data-testid="stThumbValue"] {
        display: none !important;
    }
    
    /* 🌟 [수정됨] 7. 슬라이더 색상 무조건 강제 변경 🌟 */
    
    /* 슬라이더 밑바탕(빈 트랙) -> 뚜렷한 회색 */
    div[data-baseweb="slider"] > div > div {
        background-color: #e6e6e6 !important; 
        background-image: none !important;
    }
    
    /* 슬라이더 채워진 선 -> 주황색 */
    div[data-baseweb="slider"] > div > div > div:first-child {
        background-color: #ff7f0e !important;
        background-image: none !important;
    }

    /* 슬라이더 손잡이 -> 테두리 없는 흰색 + 옅은 그림자 */
    div[role="slider"] {
        background-color: white !important; 
        border: none !important; 
        box-shadow: 0px 2px 5px rgba(0,0,0,0.2) !important; 
    }
    /* 손잡이를 클릭했을 때 생기는 테두리도 제거 */
    div[role="slider"]:focus {
        outline: none !important;
        box-shadow: 0px 2px 5px rgba(0,0,0,0.2) !important;
    }

    /* 8. 슬라이더 밑에 끈질기게 남아있던 '기본 눈금칸' 완벽 박멸 */
    div[data-testid="stTickBar"],
    div[data-testid="stSliderTickBar"] {
        display: none !important;
    }

    /* 9. 슬라이더 양옆에 0과 20 나란히 배치 + 밑에 남는 빈 공간(여백) 압축 */
    div[data-testid="stSlider"] {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        margin-bottom: -15px !important;
    }
    div[data-testid="stSlider"]::before {
        content: '0';
        color: #838383;
        margin-right: 12px;
        font-size: 13px;
    }
    div[data-testid="stSlider"]::after {
        content: '20';
        color: #838383;
        margin-left: 12px;
        font-size: 13px;
    }
    div[data-testid="stSlider"] > div[data-baseweb="slider"] {
        flex-grow: 1 !important;
        width: 100% !important;
    }
    </style>
""", unsafe_allow_html=True)

# 제목과 설명
st.markdown("<h1 style='text-align: center;'>모임 회비 관리 계산기</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.</p>", unsafe_allow_html=True)
st.write("")

# --- 상태 저장(Session State) 초기화 ---
if 'total_amount' not in st.session_state:
    st.session_state.total_amount = 100000
if 'people' not in st.session_state:
    st.session_state.people = 4
if 'slider_key' not in st.session_state:
    st.session_state.slider_key = 10
if 'num_key' not in st.session_state:
    st.session_state.num_key = 10
if 'per_person' not in st.session_state:
    st.session_state.per_person = 0
if 'total_with_tip' not in st.session_state:
    st.session_state.total_with_tip = 0

# 팁 비율 동기화 및 초기화 함수
def update_from_slider():
    st.session_state.num_key = st.session_state.slider_key
def update_from_num():
    st.session_state.slider_key = st.session_state.num_key
def reset_tip():
    st.session_state.slider_key = 10
    st.session_state.num_key = 10

# Clear 버튼 초기화 함수
def clear_inputs():
    st.session_state.total_amount = 100000
    st.session_state.people = 4
    st.session_state.slider_key = 10
    st.session_state.num_key = 10
    st.session_state.per_person = 0
    st.session_state.total_with_tip = 0

# --- 화면 구성 ---
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.number_input("총 금액 (원)", step=1000, key='total_amount')
        st.number_input("인원 수 (명)", step=1, key='people')
        
        st.write("") # 간격 살짝 띄우기
        
        # 🌟 팁 비율 영역
        tip_label_col, tip_num_col, tip_reset_col = st.columns([5, 1.5, 0.8])
        
        with tip_label_col:
            st.markdown("<div style='padding-top: 8px; font-size: 14px;'>팁/서비스 비율 (%)</div>", unsafe_allow_html=True)
        with tip_num_col:
            st.number_input("팁", 0, 20, key="num_key", on_change=update_from_num, label_visibility="collapsed")
        with tip_reset_col:
            st.button("↺", on_click=reset_tip, use_container_width=True)
        
        # 🌟 슬라이더 (칸 나누기 없이 기본 슬라이더만 사용!)
        st.slider("팁", 0, 20, key="slider_key", on_change=update_from_slider, label_visibility="collapsed")
        
        st.write("") # 버튼 위 간격 살짝 띄우기
        
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            st.button("Clear", on_click=clear_inputs, use_container_width=True)
        with btn_col2:
            submit_btn = st.button("Submit", type="primary", use_container_width=True)

with col2:
    with st.container(border=True):
        if submit_btn:
            if st.session_state.people > 0:
                st.session_state.total_with_tip = int(st.session_state.total_amount * (1 + st.session_state.slider_key / 100))
                st.session_state.per_person = int(st.session_state.total_with_tip / st.session_state.people)
        
        st.text_input("1인당 금액 (원)", value=st.session_state.per_person, disabled=True)
        st.text_input("팁 포함 총 금액 (원)", value=st.session_state.total_with_tip, disabled=True)