import streamlit as st
import time
import base64
import textwrap

# 定义一个读取图片并转码的函数
def get_image_base64(path):
    with open(path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# 【这里修改为你图片的实际路径】
# 建议使用 r"路径" 防止反斜杠报错
img_local_path = "three.jpg"
img_base64 = get_image_base64(img_local_path)


# 1. 页面基本配置：宽屏模式
st.set_page_config(page_title="神秘特调生成器", page_icon="🍸", layout="wide")


# 2. 注入深度定制的 CSS 样式
def inject_custom_css():
    st.markdown(
        """
        <style>
        /* --- 全局背景与强制不换行 --- */
        .stApp { background-color: #000000 !important; }
        header { visibility: hidden; }

        h1 { text-align: center !important; color: #ffffff !important; white-space: nowrap !important; margin-bottom: 5px !important;}
        .subtitle { color: #aaaaaa !important; font-size: 18px; text-align: center; margin-bottom: 40px; white-space: nowrap !important;}
        .stMarkdown, p, span { text-align: center !important; color: #ffffff !important; }

        /* --- 主按钮样式 --- */
        div[data-testid="stButton"] button[kind="primary"] {
            background-color: transparent !important;
            color: #f1c40f !important; 
            border: 2px solid #f1c40f !important; 
            border-radius: 20px !important;
            padding: 10px 40px !important;
            font-size: 18px !important;
            font-weight: bold !important;
            transition: all 0.3s ease !important;
            width: 100%;
        }
        div[data-testid="stButton"] button[kind="primary"]:hover {
            background-color: #f1c40f !important;
            color: #000000 !important;
        }

        /* --- 隐藏的寻找按钮样式 --- */
        div[data-testid="stButton"] button[kind="secondary"] {
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
            height: 200px !important; 
            width: 100% !important;
            border-radius: 20px !important; 
            transition: all 0.5s ease !important;
        }
        div[data-testid="stButton"] button[kind="secondary"] p { color: transparent !important; }
        div[data-testid="stButton"] button[kind="secondary"]:hover {
            background-color: rgba(255, 255, 255, 0.05) !important; 
            border: 1px dashed #555555 !important;
            cursor: crosshair; 
        }
        div[data-testid="stButton"] button[kind="secondary"]:hover p { color: #f1c40f !important; }

        /* --- 输入框约束 --- */
        div[data-testid="stTextInput"] { max-width: 350px !important; margin: 0 auto !important; }
        div[data-testid="stTextInput"] label { justify-content: center !important; color: #cccccc !important; font-size: 14px !important; }
        div[data-testid="stTextInput"] input {
            text-align: center !important; background-color: #1a1a1a !important;
            color: #ffffff !important; border: 1px solid #444444 !important; border-radius: 10px !important;
        }
        div[data-testid="stTextInput"] input:focus { border-color: #f1c40f !important; }
        .stProgress > div > div > div > div { background-color: #f1c40f !important; }

        div[data-testid="stImage"] { display: flex; justify-content: center; }
        div[data-testid="stImage"] img { border-radius: 15px; } 
        </style>
        """,
        unsafe_allow_html=True
    )


inject_custom_css()

if 'generated' not in st.session_state: st.session_state['generated'] = False
if 'user_name' not in st.session_state: st.session_state['user_name'] = ""
if 'found_1' not in st.session_state: st.session_state.found_1 = False
if 'found_2' not in st.session_state: st.session_state.found_2 = False
if 'found_3' not in st.session_state: st.session_state.found_3 = False

# 直接写文件名即可（因为它们和代码在同一个文件夹）
# 备用方案：带 'r' 的绝对路径
GORILLA_1 = "CHY.jpg"
GORILLA_2 = "HU.jpg"
GORILLA_3 = "CHJ.jpg"
# ==========================================
# --- 逻辑 A：寻宝与输入页面 (超宽屏排版) ---
# ==========================================
if not st.session_state['generated']:

    st.markdown("<br>", unsafe_allow_html=True)

    t_col1, t_col2, t_col3 = st.columns([1, 2.5, 1])
    with t_col1:
        if not st.session_state.found_1:
            if st.button("✨ 抓住你了", key="btn1", type="secondary"):
                st.session_state.found_1 = True
                st.rerun()
        else:
            st.image(GORILLA_1, width=600)

    m_col1, m_col2, m_col3 = st.columns([1, 2.5, 1])
    with m_col2:
        st.markdown("<h1>🍹 灵魂配方提取器</h1>", unsafe_allow_html=True)
        st.markdown("<p class='subtitle'>在星辰中寻找属于你的味道</p>", unsafe_allow_html=True)

        name_input = st.text_input("请输入 3 个字母缩写 (如: ABC)", max_chars=3).upper()
        st.markdown("<br>", unsafe_allow_html=True)

        btn_col1, btn_col2, btn_col3 = st.columns([1, 1.5, 1])
        with btn_col2:
            if st.button("开启神秘仪式", type="primary", use_container_width=True):
                if not (st.session_state.found_1 and st.session_state.found_2 and st.session_state.found_3):
                    st.warning("🔮 姐还没有找齐 3 位隐藏的微醺伙伴！！（提示：鼠标在页面四个角落探索一下）")
                elif len(name_input) < 1:
                    st.warning("请留下你的记号（输入字母）")
                else:
                    st.session_state['user_name'] = name_input
                    st.session_state['generated'] = True
                    st.rerun()

    with m_col3:
        st.markdown("<br><br>", unsafe_allow_html=True)
        if not st.session_state.found_2:
            if st.button("✨ 抓住你了", key="btn2", type="secondary"):
                st.session_state.found_2 = True
                st.rerun()
        else:
            st.image(GORILLA_2, width=900)

    b_col1, b_col2, b_col3 = st.columns([1, 2.5, 1])
    with b_col1:
        st.markdown("<br>", unsafe_allow_html=True)
        if not st.session_state.found_3:
            if st.button("✨ 抓住你了", key="btn3", type="secondary"):
                st.session_state.found_3 = True
                st.rerun()
        else:
            st.image(GORILLA_3, width=600)

# ==========================================
# --- 逻辑 B：展示页面 ---
# ==========================================
else:
    name = st.session_state['user_name']

    if name == "CHJ":
        # 【气球优化】：放在最外层，加一点延迟，制造全屏爆发感
        for _ in range(4):
            st.balloons()
            time.sleep(0.15)

    res_col1, res_col2, res_col3 = st.columns([1, 2, 1])
    with res_col2:
        if name == "CHJ":
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown(
                """
                <div style="display: flex; justify-content: center; align-items: center; gap: 15px;">
                    <h1 style='color: #f1c40f; margin: 0;'>✨ 仲夏夜之梦 ✨</h1>
                </div>
                <p style='font-size: 20px; color: #bdc3c7; margin-top: 10px;'>大美女 专属生日限定配方</p>
                """, unsafe_allow_html=True
            )
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown("<h3>🍸 调配细节（文献来源：小红书😏）</h3>", unsafe_allow_html=True)
            st.markdown("<hr style='border-color: #333; width: 80%; margin: 0 auto;'>", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)


            st.markdown(
                """
                <div style="text-align: center; line-height: 2.5; font-size: 18px;">
                    <b>🥃 基酒:</b> 白朗姆酒 (30ml)<br>
                    <b>🧃 主体:</b> 茉莉清茶 + 半瓶养乐多<br>
                    <b>🌿 点缀:</b> 满杯碎冰与新鲜薄荷叶
                </div>
                """, unsafe_allow_html=True
            )
            st.markdown("<br><br>", unsafe_allow_html=True)

            col_p1, col_p2, col_p3 = st.columns(3)
            with col_p1:
                st.markdown("<p style='margin-bottom: 5px;'>🍬 甜度</p>", unsafe_allow_html=True)
                st.progress(70)
            with col_p2:
                st.markdown("<p style='margin-bottom: 5px;'>🥴 微醺</p>", unsafe_allow_html=True)
                st.progress(40)
            with col_p3:
                st.markdown("<p style='margin-bottom: 5px;'>🛠️ 难度</p>", unsafe_allow_html=True)
                st.progress(20)

            st.markdown("<br>", unsafe_allow_html=True)
            st.info("💡 调酒指南：杯中加满碎冰，先倒入朗姆酒和清茶，最后缓缓注入养乐多，感受云雾般的流动感。")

            # ---------------- 终极替换部分开始 ----------------

            # ---------------- 终极替换部分开始 ----------------

            # 随便怎么缩进都可以，这里写得尽量紧凑
            raw_html = f"""
                        <style>
                        #envelope-checkbox {{ display: none; }}
                        .envelope-cover {{ cursor: pointer; display: block; padding: 30px 20px; border: 2px dashed #555; border-radius: 15px; background-color: #1a1a1a; transition: all 0.3s ease; margin-top: 20px; }}
                        .envelope-cover:hover {{ border-color: #f1c40f; background-color: rgba(241, 196, 15, 0.05); transform: translateY(-5px); }}
                        .letter-content-wrapper {{ max-height: 0px; opacity: 0; overflow: hidden; transition: max-height 1.5s ease-in-out, opacity 1.2s ease-in-out; }}
                        #envelope-checkbox:checked ~ .letter-content-wrapper {{ max-height: 2500px; opacity: 1; }}
                        #envelope-checkbox:checked ~ .envelope-cover .click-hint {{ display: none; }}
                        #envelope-checkbox:checked ~ .envelope-cover .opened-hint {{ display: block !important; }}
                        </style>
                        <div style="border: 1px solid #f1c40f; background-color: #111111; padding: 40px 20px; border-radius: 15px; margin-top: 50px; text-align: center;">
                            <input type="checkbox" id="envelope-checkbox">
                            <label for="envelope-checkbox" class="envelope-cover">
                                <h2 style="color: #ffffff; margin: 0;">💌 你有一封未读的专属信件</h2>
                                <p class="click-hint" style="color: #f1c40f; font-size: 16px; margin-top: 15px; margin-bottom: 0;">( 点击拆开 )</p>
                                <p class="opened-hint" style="color: #888; font-size: 14px; margin-top: 15px; margin-bottom: 0; display: none;">( 再次点击可收起 )</p>
                            </label>
                            <div class="letter-content-wrapper">
                                <div style="padding-top: 50px;">
                                    <h3 style="color: #f1c40f; margin-bottom: 30px;">Happy Birthday!</h3>
                                    <img src="data:image/jpg;base64,{img_base64}" style="width: 100%; max-width: 450px; border-radius: 10px; margin-bottom: 30px; border: 1px solid #333;">
                                    <p style="color: #ffffff; line-height: 2;">代码可以随机生成一万种组合</p>
                                    <p style="color: #ffffff; line-height: 2; margin-bottom: 30px;">但这个配方是写在程序第210行的唯一</p>
                                    <p style="font-size: 20px; color: #ffffff; line-height: 2.2;">
                                        <b>祝 *++大美女 生日快乐🥂<br>竟然已经到了认识的第六年😭<br>时间过的飞飞又快快<br>努力朝着未来生活在一个城市的目标迈进！！✊<br>祝我们一天更比一天，一节更比六节强！</b>
                                    </p>
                                </div>
                            </div>
                        </div>
                        """

            # 【终极杀手锏】：用 Python 瞬间把上面的长篇大论压缩成没有任何换行和空格的单行字符串
            clean_html = "".join([line.strip() for line in raw_html.split("\n")])

            # 渲染给 Streamlit
            st.markdown(clean_html, unsafe_allow_html=True)

            # ---------------- 终极替换部分结束 ----------------

            # ---------------- 终极替换部分结束 ----------------
        else:
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown(f"<h1>你的专属特调：字母 {name}</h1>", unsafe_allow_html=True)
            st.markdown("<hr style='border-color: #333; width: 60%; margin: 0 auto;'>", unsafe_allow_html=True)
            st.markdown(f"<p style='margin-top: 20px;'>正在为你生成基于字母 {name} 的神秘组合...</p>",
                        unsafe_allow_html=True)
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown("<h3>🧊 伏特加 + 🍇 葡萄汁 + 🍋 柠檬</h3>", unsafe_allow_html=True)
            st.progress(50)
            st.markdown("<p style='color: #888; margin-top: 20px;'>“生活偶尔平淡，调酒可以浪漫。”</p>",
                        unsafe_allow_html=True)

        st.markdown("<br><br>", unsafe_allow_html=True)
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1.5, 1])
        with col_btn2:
            if st.button("重新开启仪式", type="primary", use_container_width=True):
                st.session_state['generated'] = False
                st.session_state.found_1 = False
                st.session_state.found_2 = False
                st.session_state.found_3 = False
                st.session_state['user_name'] = ""
                st.rerun()