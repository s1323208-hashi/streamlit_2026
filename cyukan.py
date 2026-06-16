import streamlit as st
import random

# アプリ全体のタイトルやアイコンを設定
st.set_page_config(page_title="アメリカおすすめスポット診断", page_icon="🇺🇸", layout="centered")

# カラー設定 藤色ベース
fujiiro_bg = "#E6E6FA"      # 薄い藤色
fujiiro_accent = "#DCD0FF"  # やや赤みのある藤色
text_color = "#2E0854"      # 濃い紫（文字用）

# タイトルエリア（藤色の背景ボックス）
st.markdown(
    f"""
    <div style="background-color: {fujiiro_bg}; padding: 20px; border-radius: 10px; border-left: 8px solid {text_color};">
        <h1 style="color: {text_color}; margin: 0; font-size: 28px;">🇺🇸 アメリカおすすめスポット診断アプリ</h1>
        <p style="color: {text_color}; margin: 5px 0 0 0; opacity: 0.8;">気分・予算・同行者を選んで、あなたにぴったりなアメリカの観光地とツアープランを診断しましょう。</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# 1. ユーザー入力エリア
mood_options = [
    "大自然に癒やされたい", 
    "エンタメ・都会を満喫したい", 
    "とにかくのんびりリゾート", 
    "カジノや夜景で刺激が欲しい",
    "歴史や政治、アメリカの起源に触れたい",
    "最先端のITやカルチャーを体感したい"
]
selected_mood = st.radio("今のアメリカ旅行の気分は？", mood_options)

budget = st.slider("1日あたりの予算は？ (円)", min_value=5000, max_value=50000, step=5000, value=20000)

companion_options = ["一人で", "友達と", "家族と", "デート", "ビジネス・出張"]
selected_companion = st.selectbox("誰と行きますか？", companion_options)

st.markdown("---")

# 2. 診断実行ボタンと結果表示
if st.button("おすすめスポットを診断する！", type="primary"):
    
    # 診断ロジック（スポット決定）
    if selected_mood == "大自然に癒やされたい":
        if budget < 20000:
            title = "ハワイ・ダイヤモンドヘッド（トレッキング）"
            description = "予算を抑えつつ、美しい海と山を両方楽しめる定番スポット。爽やかな風と大自然に癒やされましょう！"
        elif budget < 35000:
            title = "ヨセミテ国立公園（カリフォルニア）"
            description = "巨大な岩壁や美しい滝、巨大なセコイアの森に囲まれた、全米屈指の人気を誇る国立公園です。"
        else:
            title = "雄大なるグランドキャニオン国立公園"
            description = "一生に一度は見たい絶景。地球の歴史を感じる大峡谷を前にすれば、日頃の悩みも吹き飛びます。"

    elif selected_mood == "エンタメ・都会を満喫したい":
        if budget < 25000:
            title = "本場ロサンゼルス・ハリウッド"
            description = "映画の都ハリウッドで有名人の手形を見たり、映画のロケ地を巡ったり。都会の刺激とエンタメを手軽に楽しめます。"
        else:
            title = "世界の中心！ニューヨーク・タイムズスクエア"
            description = "ネオンまたたく眠らない街。本場のブロードウェイミュージカルを鑑賞したり、最先端の芸術やショッピングを贅沢に楽しむスタイルです。"

    elif selected_mood == "とにかくのんびりリゾート":
        if budget < 30000:
            title = "常夏の楽園 ハワイ・ワイキキビーチ"
            description = "何も考えずに砂浜でのんびり過ごす贅沢。日本語も通じやすく、治安も比較的良いため、どんなシーンでも安心してリフレッシュできます。"
        else:
            title = "フロリダ・キーウェスト"
            description = "アメリカ最南端のリゾート地。海の上を走るセブンマイルブリッジを渡り、美しい夕日とコロニアルな街並みを贅沢に楽しめます。"

    elif selected_mood == "カジノや夜景で刺激が欲しい":
        title = "不夜城 ラスベガス・ストリップ"
        description = "豪華絢爛なホテルが立ち並び、夜通しカジノや世界最高峰のショーが楽しめるエンターテインメント都市です。"

    elif selected_mood == "歴史や政治、アメリカの起源に触れたい":
        if budget < 20000:
            title = "歴史の街 フィラデルフィア"
            description = "独立宣言が採択されたアメリカ建国の地。独立記念館や自由の鐘など、アメリカの歴史の始まりを深く学ぶことができます。"
        else:
            title = "首都 ワシントンD.C."
            description = "ホワイトハウスや国会議事堂が集まる政治の中心地。スミソニアン博物館群は入場無料で、最高峰の歴史や科学、芸術に触れられます。"

    else:  # 最先端のITやカルチャーを体感したい
        if budget < 30000:
            title = "ポートランド（オレゴン州）"
            description = "「全米で最も住みたい街」と言われるカルチャーの発信地。独自のカフェ文化やDIY精神、豊かなリサイクル文化を体感できます。"
        else:
            title = "シリコンバレー ＆ サンフランシスコ"
            description = "AppleやGoogleなど世界を動かすテック企業が集まる聖地。最先端のビジネスの空気を感じつつ、ゴールデンゲートブリッジ観光も楽しめます。"

    # 各スポットに対する10パターンの詳細フィードバック・ツアープラン
    feedbacks = [
        "【王道満喫プラン】まずは現地のランドマークを制覇！初日は主要観光地を巡り、夜はローカルに人気のリブステーキを堪能する大満足のプランです。",
        "【贅沢ラグジュアリープラン】少し予算をプラスして、ワンランク上のディナーや絶景が見えるホテル客室をキープ。大人の贅沢を味わう旅です。",
        "【映え・フォトジェニックスペシャル】カメラ（スマホ）の準備はOK？現地で最もSNS映えする隠れスポットや、夕暮れ時のベストアングルを巡ります。",
        "【暮らすように旅するローカルプラン】観光地化された場所をあえて避け、地元のスーパーや朝市、公園でのんびり過ごして現地の空気感に染まる旅です。",
        "【弾丸アクティブプラン】朝から晩までスケジュールを凝縮！人気のオプショナルツアーを組み込み、1日で3箇所ものハイライトを効率よく制覇します。",
        "【のんびりチル旅プラン】予定を詰め込みすぎず、午前中はカフェで読書、午後は街並みを散策。心のリフレッシュを最優先にした癒やしの行程です。",
        "【カルチャー＆アート深掘りツアー】現地の美術館や歴史的建造物、または最先端のデザインショップをじっくり巡り、知的好奇心を満たす知的なプランです。",
        "【グルメ特化型・食べ歩きプラン】地元の名物料理から、今話題のフードトラック、少し贅沢なクラフトビールバーまで、現地の『食』を徹底的に遊び尽くします。",
        "【隠れた名所発見プラン】ガイドブックの隅にしか載っていないような、知る人ぞ知る絶景ポイントや、地元の人が愛する隠れ家スポットへご案内します。",
        "【ショッピング＆お土産ハント】大型アウトレットや現地のセレクトショップを巡り、日本未上陸のブランドや、センスの良いばら撒き土産を効率よく買い集めるプランです。"
    ]
    
    # 10パターンの中からランダムで1つを抽出
    selected_feedback = random.choice(feedbacks)

    # 結果表示（藤色のボックス）
    st.markdown("### 診断結果")
    st.markdown(
        f"""
        <div style="background-color: {fujiiro_bg}; padding: 20px; border-radius: 10px; border: 2px solid {fujiiro_accent}; margin-bottom: 20px;">
            <h3 style="color: {text_color}; margin-top: 0;">🎯 おすすめは 【{title}】</h3>
            <p style="color: black; font-weight: bold;">{description}</p>
            <hr style="border-top: 1px dashed {text_color};">
            <h4 style="color: {text_color}; margin-bottom: 5px;">📋 あなたへのおすすめツアープラン（10プランより厳選）</h4>
            <p style="color: #333; font-size: 15px; background: #fff; padding: 10px; border-radius: 5px;">{selected_feedback}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # JTBツアープラン誘導セクション
    st.markdown(
        f"""
        <div style="background-color: #FFF0F5; padding: 15px; border-radius: 8px; border: 1px solid #FFB6C1; text-align: center; margin-bottom: 20px;">
            <p style="color: #C71585; margin: 0 0 10px 0; font-weight: bold;">✈️ さっそく「{title}」への具体的なツアーを探してみませんか？</p>
            <a href="https://www.jtb.co.jp/" target="_blank" style="background-color: #D11B24; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block;">JTBでアメリカ旅行のプランを見る</a>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # 同行者に応じた追加コメント
    if selected_companion == "友達と":
        st.info("👥 友達同士なら、フォトジェニックな場所でたくさん写真を撮り合うのが盛り上がりますよ！")
    elif selected_companion == "デート":
        st.info("💕 デートなら、ロマンチックな夜景スポットや、雰囲気の良いレストランを予約しておくのがおすすめです。")
    elif selected_companion == "一人で":
        st.info("🧘‍♀️ 自分のペースで自由気ままに！現地のオプショナルツアーなどに参加すると、新しい出会いがあるかもしれません。")
    elif selected_companion == "家族と":
        st.info("👨‍👩‍👧‍👦 移動がスムーズなレンタカーの利用や、休憩が挟みやすいゆったりしたスケジュールが鍵です。")
    elif selected_companion == "ビジネス・出張":
        st.info("💼 出張やビジネスの合間なら、駅や空港からのアクセスが良い観光地や、Wi-Fi環境の整ったカフェ巡りが効率的でおすすめです。")

st.markdown("---")
st.success("✅ あなただけのアメリカ旅行診断アプリが完成しました！")
