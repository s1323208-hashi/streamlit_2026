import streamlit as st

# --- サイドバーの設定 ---
st.sidebar.title("メニュー")
# ラジオボタンで画面を切り替えられるようにします
page = st.sidebar.radio("移動する", ["プロフィール", "スキル・趣味", "連絡先"])

# --- メイン画面の設定 ---
if page == "プロフィール":
st.title("👤 自己紹介プロフィール")
st.write("---") # 区切り線

# 2つの列（カラム）を作って、左にアイコン、右に名前などを配置
col1, col2 = st.columns([1, 2])

with col1:
# 本来は画像ファイルを指定できますが、まずは絵文字で代用
st.fontsize = 100
st.markdown("<h1 style='text-align: center; font-size: 80px;'>👨‍💻</h1>", unsafe_allow_html=True)

with col2:
st.subheader("お名前 / ニックネーム")
st.write("ここにあなたの名前を入力してください。")
st.write("**一言:** はじめまして！現在Streamlitを使ってWebアプリの開発を勉強しています。")

st.write("---")
st.subheader("📝 自己紹介")
st.write("""
ここにあなたの詳しい経歴や、今がんばっていること、これから挑戦したいことなどを自由に書いてみましょう。
複数行の文章もこうやって簡単に書くことができます。
""")

elif page == "スキル・趣味":
st.title("🛠 スキル & 🎨 趣味")
st.write("---")

# スキルを箇条書きで紹介
st.subheader("プログラミングスキル")
st.markdown("- **Python:** 基礎学習中 🐍")
st.markdown("- **HTML / CSS:** 簡単な修正が可能 💻")

# 趣味のセクション
st.subheader("マイブーム・趣味")
st.write("私の趣味は〇〇です。休みの日はよく〇〇をしています！")

elif page == "連絡先":
st.title("✉️ お問い合わせ・リンク")
st.write("---")