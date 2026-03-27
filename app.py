import streamlit as st
import time

# --- ページ設定 ---
st.set_page_config(
    page_title="US-ONE Books - 在庫AIマッチング",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- カスタムCSS (書店らしい清潔感・知性・信頼感) ---
st.markdown("""
<style>
    /* 全体の背景色（生成り色）と基本フォント設定 */
    .stApp {
        background-color: #fcfbf9;
        font-family: 'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif;
        color: #2c2925;
    }
    
    /* 深い緑色のヘッダーテキスト */
    h1, h2, h3 {
        color: #0e3e2c !important;
    }

    /* 検索ボタン等のスタイル */
    .stButton>button {
        background-color: #0e3e2c;
        color: #fcfbf9;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
        transition: all 0.3s;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #165b41;
        color: white;
    }

    /* 棚番号の強調表示クラス */
    .shelf-location {
        background-color: #e8f0eb;
        border-left: 6px solid #0e3e2c;
        padding: 15px;
        margin: 15px 0;
        border-radius: 4px;
        font-size: 1.2rem;
        font-weight: bold;
        color: #0e3e2c;
    }

    /* AI提案理由のボックス */
    .ai-reason-box {
        background-color: #ffffff;
        border: 1px solid #d3d9d6;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .ai-magic-text {
        color: #b07d35; /* 落ち着いたゴールド系 */
        font-weight: bold;
        font-size: 0.9rem;
        margin-bottom: 8px;
    }

    /* フッター */
    .footer {
        margin-top: 50px;
        padding-top: 20px;
        border-top: 1px solid #e0e0e0;
        font-size: 0.8rem;
        color: #7a7a7a;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- モックデータ (在庫DB) ---
INVENTORY_DB = [
    {
        "id": "B001",
        "title": "マネジメントの基本と原則",
        "author": "P.F.ドラッカー",
        "stock": 0,  # 意図的に欠品状態として設定（AI提案のトリガー）
        "shelf": "A-12-上段",
        "keywords": ["リーダーシップ", "マネジメント", "組織改革", "悩み"],
        "description": "マネジメントの父と呼ばれるドラッカーの不朽の名作。組織のあり方を問う。"
    },
    {
        "id": "B002",
        "title": "恐れのない組織",
        "author": "エイミー・C・エドモンドソン",
        "stock": 3,
        "shelf": "A-14-中段",
        "keywords": ["リーダーシップ", "心理的安全性", "チームビルディング", "マネジメント", "悩み"],
        "description": "「心理的安全性」がチームのパフォーマンスをどう上げるかを科学的に解説。"
    },
    {
        "id": "B003",
        "title": "人を動かす",
        "author": "D.カーネギー",
        "stock": 5,
        "shelf": "B-03-下段",
        "keywords": ["人間関係", "コミュニケーション", "リーダーシップ"],
        "description": "対人関係の原則を具体的なエピソードと共に解説した自己啓発の金字塔。"
    },
    {
        "id": "B004",
        "title": "7つの習慣",
        "author": "スティーブン・R・コヴィー",
        "stock": 2,
        "shelf": "B-05-上段",
        "keywords": ["自己啓発", "人生", "成功"],
        "description": "真の成功を得るための原則をまとめた世界的ベストセラー。"
    }
]

# --- ヘッダー領域 ---
st.markdown("<h1>US-ONE Books</h1>", unsafe_allow_html=True)
st.markdown("<h3>在庫AIマッチングシステム MVP</h3>", unsafe_allow_html=True)
st.write("お客様の探している書籍名、または今抱えている「悩み」を入力してください。")

# --- 検索UI ---
query = st.text_input(" ", placeholder="例：マネジメント、リーダーシップで悩んでいる...")
search_clicked = st.button("店内在庫を検索 / AIへ相談する")

# --- ロジック実装 ---
if search_clicked and query:
    with st.spinner("店内在庫とAI推論エンジンを照会中..."):
        time.sleep(1.5) # AIの思考時間を演出

    # 簡易的な検索ロジック
    search_words = query.replace("で悩んでいる", "").replace("について", "").replace(" ", "　").split("　")
    
    # 完全にタイトルに一致するものを探す（優先）
    exact_match = next((book for book in INVENTORY_DB if any(word in book["title"] for word in search_words)), None)
    
    # キーワードから探す（悩み検索・代替検索用）
    keyword_matches = [book for book in INVENTORY_DB if any(word in kw for word in search_words for kw in book["keywords"])]

    # 1. 指名買いで在庫がある場合
    if exact_match and exact_match["stock"] > 0:
        st.success(f"お探しの書籍は店内に **在庫がございます**！")
        
        # キラーUX: 正確な棚番号の強調表示
        st.markdown(f"""
        <div class="shelf-location">
            📍 現在地からすぐです<br>
            棚番号: <strong>{exact_match['shelf']}</strong>
        </div>
        """, unsafe_allow_html=True)
        
        st.write(f"**書名**: {exact_match['title']}")
        st.write(f"**著者**: {exact_match['author']}")
        st.write(f"**現在の在庫数**: {exact_match['stock']}冊")
        
        # 取り置きリクエストボタン（無駄足防止）
        if st.button("この本をレジで取り置く（確実にご購入いただけます）", key="reserve_1"):
            st.success("✅ レジスタッフへの取り置き指示が完了しました。手ぶらでレジまでお越しください。")

    # 2. 指名買いだが在庫がない場合 または 悩みによる検索
    elif (exact_match and exact_match["stock"] == 0) or keyword_matches:
        if exact_match:
            st.warning(f"申し訳ありません。お探しの「{exact_match['title']}」は現在品切れ中、または入荷待ちです。")
        else:
            st.info("入力されたキーワードに関連する店内書籍を分析しました。")

        st.markdown("#### 💡 AIからの代替提案（店内在庫あり）")
        
        # 在庫があるものの中から代替案を選ぶ
        available_alts = [b for b in keyword_matches if b["stock"] > 0]
        if not available_alts:
            # マッチがない場合は汎用的に提案（デモ用フォールバック）
            available_alts = [b for b in INVENTORY_DB if b["stock"] > 0]
            
        proposal = available_alts[0] # デモ用として先頭を提案
        
        # AIの提案理由（キラーロジック）
        st.markdown(f"""
        <div class="ai-reason-box">
            <div class="ai-magic-text">✨ US-ONE AI 分析レポート</div>
            <strong>提案書籍：『{proposal['title']}』 (著者: {proposal['author']})</strong><br><br>
            【提案理由】<br>
            お客様がお求めのテーマ（組織・チームの課題解決）において、欠品中の書籍と同等の本質的価値を提供できる一冊です。特に本作は「心理的安全性」という実践的アプローチからチームの生産性を高める手法に特化しており、現場ですぐに活かせる知見が豊富に含まれています。
        </div>
        """, unsafe_allow_html=True)

        # キラーUX: 正確な棚番号の強調表示
        st.markdown(f"""
        <div class="shelf-location">
            📍 こちらの書籍は現在店内に在庫がございます<br>
            棚番号: <strong>{proposal['shelf']}</strong>
        </div>
        """, unsafe_allow_html=True)

        # 取り置きリクエストボタン
        if st.button("この代替案をレジで取り置く", key="reserve_2"):
            st.success(f"✅ 「{proposal['title']}」の取り置き指示が完了しました。レジまでお越しください。スタッフがご用意してお待ちしております。")

    else:
        st.error("該当するテーマの書籍が見つかりませんでした。お手数ですがスタッフにお声がけください。")

# --- フッター（リーガル＆トラスト） ---
st.markdown("""
<br><br><br>
<div class="footer">
    <p>※ 本システムはAIを活用して最適な書籍をご提案しています。提案内容の完全なる妥当性および問題解決を法的に保証するものではありません。</p>
    <p><a href="#" style="color: #0e3e2c;">プライバシーポリシー（個人情報の取り扱いについて）</a></p>
    <p>© 2026 US-ONE Inc. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
