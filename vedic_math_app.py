import streamlit as st
import random
import time

# 設定頁面配置
st.set_page_config(
    page_title="吠陀數學速算大師",
    page_icon="🧮",
    layout="wide"
)

# 音效播放函數 (使用 HTML5 Audio)
def play_sound(is_correct):
    if is_correct:
        # 正確音效 (Ding)
        audio_html = """
        <audio autoplay>
        <source src="https://www.soundjay.com/buttons/sounds/button-3.mp3" type="audio/mpeg">
        </audio>
        """
    else:
        # 錯誤音效 (Buzz)
        audio_html = """
        <audio autoplay>
        <source src="https://www.soundjay.com/buttons/sounds/button-10.mp3" type="audio/mpeg">
        </audio>
        """
    st.markdown(audio_html, unsafe_allow_html=True)

# 初始化 Session State (用於儲存題目和狀態)
if 'current_q' not in st.session_state:
    st.session_state.current_q = None
if 'q_type' not in st.session_state:
    st.session_state.q_type = None

# --- 側邊欄導航 ---
st.sidebar.title("🧮 吠陀數學導航")
menu = st.sidebar.radio(
    "選擇課程章節：",
    ("🏠 首頁", "1️⃣ 加法：點點法", "2️⃣ 減法：閃電減法", "3️⃣ 乘法：基數與蝴蝶", "4️⃣ 除法：神奇除法")
)

# --- 產生題目的邏輯 ---
def generate_question(category):
    if category == "add":
        # 產生 5 個個位數相加
        nums = [random.randint(1, 9) for _ in range(5)]
        return {"nums": nums, "ans": sum(nums)}
    
    elif category == "sub":
        # 1000, 10000 減任意數
        base = random.choice([1000, 10000])
        subtrahend = random.randint(base // 10, base - 1)
        return {"base": base, "sub": subtrahend, "ans": base - subtrahend}
    
    elif category == "mul":
        # 混合：基數法 (90-109) 或 通用兩位數
        type_ = random.choice(["base", "general"])
        if type_ == "base":
            n1 = random.randint(91, 99)
            n2 = random.randint(91, 99)
        else:
            n1 = random.randint(11, 99)
            n2 = random.randint(11, 99)
        return {"n1": n1, "n2": n2, "ans": n1 * n2, "type": type_}
    
    elif category == "div":
        # 除以 9
        divisor = 9
        dividend = random.randint(20, 900)
        return {"dividend": dividend, "divisor": divisor, "q": dividend // divisor, "r": dividend % divisor}

# --- 頁面內容 ---

if menu == "🏠 首頁":
    st.title("歡迎來到吠陀數學速算大師班 🎓")
    st.markdown("""
    ### 什麼是吠陀數學？
    這是一套源自印度的速算系統，能讓你像電腦一樣快速心算！
    
    ### 本 App 包含：
    * **概念教學**：複習口訣與技巧。
    * **實戰演練**：隨機出題，即時批改。
    * **音效回饋**：答對有獎勵音，答錯有提示。
    
    請從左側選單選擇您想練習的章節，開始您的速算之旅吧！
    """)
    st.image("https://images.unsplash.com/photo-1635070041078-e363dbe005cb?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80", width=600)

# --- 1. 加法章節 ---
elif menu == "1️⃣ 加法：點點法":
    st.header("第一章：加法 - 點點法 (Dot Method)")
    
    with st.expander("📖 查看教學與範例", expanded=False):
        st.markdown("""
        **核心概念**：
        當加總超過 10 時，在數字旁畫一個點（代表 10），腦中只記個位數繼續往下加。
        
        **範例**：
        ```text
          8
          5  (8+5=13，畫點，記3)
        + 9  (3+9=12，畫點，記2)
        ----
          2  (個位數寫 2，數一數有 2 個點，十位數寫 2) -> 答案 22
        ```
        """)
    
    st.subheader("📝 練習區")
    
    # 題目生成與顯示
    if st.button("🆕 出一題新題目") or st.session_state.current_q is None or st.session_state.q_type != "add":
        st.session_state.current_q = generate_question("add")
        st.session_state.q_type = "add"
        # 清除舊答案
        if 'user_ans_add' in st.session_state:
            del st.session_state['user_ans_add']

    q = st.session_state.current_q
    if q:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 請計算以下總和：")
            q_str = "\n".join([f"&nbsp;&nbsp;&nbsp;{n}" for n in q['nums']])
            st.markdown(f"**{q_str}**\n\n**+ ____**")
        
        with col2:
            user_input = st.number_input("輸入答案", step=1, key="user_ans_add")
            if st.button("提交答案"):
                if user_input == q['ans']:
                    st.success("🎉 答對了！太棒了！")
                    st.balloons()
                    play_sound(True)
                else:
                    st.error(f"❌ 答錯囉。正確答案是 {q['ans']}")
                    st.info("💡 提示：試著用點點法，超過 10 就做記號。")
                    play_sound(False)

# --- 2. 減法章節 ---
elif menu == "2️⃣ 減法：閃電減法":
    st.header("第二章：減法 - 閃電減法 (All from 9)")
    
    with st.expander("📖 查看教學與範例", expanded=False):
        st.markdown("""
        **核心口訣**：
        **All from 9 and the last from 10** (全部用 9 減，最後一位用 10 減)。
        
        **範例**： $1000 - 357$
        1. 百位 3：$9 - 3 = 6$
        2. 十位 5：$9 - 5 = 4$
        3. 个位 7 (最後一位)：$10 - 7 = 3$
        **答案：643**
        """)
        
    st.subheader("📝 練習區")
    
    if st.button("🆕 出一題新題目") or st.session_state.current_q is None or st.session_state.q_type != "sub":
        st.session_state.current_q = generate_question("sub")
        st.session_state.q_type = "sub"
    
    q = st.session_state.current_q
    if q:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"### {q['base']} - {q['sub']} = ?")
        
        with col2:
            user_input = st.number_input("輸入答案", step=1, key="user_ans_sub")
            if st.button("提交答案"):
                if user_input == q['ans']:
                    st.success("🎉 正確！你的反應真快！")
                    st.balloons()
                    play_sound(True)
                else:
                    st.error(f"❌ 加油。正確答案是 {q['ans']}")
                    play_sound(False)

# --- 3. 乘法章節 ---
elif menu == "3️⃣ 乘法：基數與蝴蝶":
    st.header("第三章：乘法 - 基數法 & 蝴蝶法")
    
    with st.expander("📖 查看教學與範例", expanded=False):
        st.markdown("""
        **1. 基數法 (接近 100)**：
        * $97 \\times 96$ (差距 -3, -4)
        * 左：$97-4=93$，右：$3\\times4=12$ $\\to$ **9312**
        
        **2. 蝴蝶法 (通用)**：
        * $21 \\times 31$
        * 右直乘 ($1\\times1=1$)
        * 交叉加 ($2\\times1 + 1\\times3 = 5$)
        * 左直乘 ($2\\times3=6$) $\\to$ **651**
        """)
        
    st.subheader("📝 練習區")
    
    if st.button("🆕 出一題新題目") or st.session_state.current_q is None or st.session_state.q_type != "mul":
        st.session_state.current_q = generate_question("mul")
        st.session_state.q_type = "mul"
    
    q = st.session_state.current_q
    if q:
        col1, col2 = st.columns(2)
        with col1:
            label = "基數法 (Base Method)" if q['type'] == "base" else "蝴蝶法 (Criss-Cross)"
            st.info(f"💡 推薦使用：{label}")
            st.markdown(f"### {q['n1']} × {q['n2']} = ?")
        
        with col2:
            user_input = st.number_input("輸入答案", step=1, key="user_ans_mul")
            if st.button("提交答案"):
                if user_input == q['ans']:
                    st.success("🎉 太神了！全對！")
                    st.balloons()
                    play_sound(True)
                else:
                    st.error(f"❌ 答錯囉。正確答案是 {q['ans']}")
                    play_sound(False)

# --- 4. 除法章節 ---
elif menu == "4️⃣ 除法：神奇除法":
    st.header("第四章：除法 - 除以 9 速算")
    
    with st.expander("📖 查看教學與範例", expanded=False):
        st.markdown("""
        **核心方法**：首位落下，往右累加。
        
        **範例**： $123 \div 9$
        1. 落下 1
        2. $1+2=3$
        3. 餘數 $3+3=6$
        **答案：13 餘 6**
        """)
        
    st.subheader("📝 練習區")
    
    if st.button("🆕 出一題新題目") or st.session_state.current_q is None or st.session_state.q_type != "div":
        st.session_state.current_q = generate_question("div")
        st.session_state.q_type = "div"
    
    q = st.session_state.current_q
    if q:
        st.markdown(f"### {q['dividend']} ÷ {q['divisor']} = ?")
        col1, col2 = st.columns(2)
        with col1:
            q_input = st.number_input("商 (Quotient)", step=1, key="user_ans_q")
        with col2:
            r_input = st.number_input("餘數 (Remainder)", step=1, key="user_ans_r")
            
        if st.button("提交答案"):
            if q_input == q['q'] and r_input == q['r']:
                st.success("🎉 完美！你已經掌握除法精髓了！")
                st.balloons()
                play_sound(True)
            else:
                st.error(f"❌ 差一點點。正確答案是：商 {q['q']}，餘數 {q['r']}")
                play_sound(False)

# 頁尾
st.markdown("---")
st.markdown("Designed with ❤️ by Gemini for Learning Vedic Math")