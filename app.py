import streamlit as st
import urllib.parse

st.set_page_config(page_title="Lost & Found Predictor", page_icon="🗺️")

st.title("🗺️ 落とし物エリア予測・捜索ナビ")
st.caption("Mac / Windows / スマホ全対応・クラウドWebアプリ")

with st.form("lost_form"):
    item_name = st.text_input("1. 紛失したアイテム", placeholder="例：黒のレザー財布、iPhone")
    last_seen = st.text_input("2. 最後に確実に確認した場所", placeholder="例：カフェAのレジ前")
    noticed_place = st.text_input("3. 紛失に気付いた場所", placeholder="例：自宅玄関")
    routes = st.text_area("4. その間の立ち寄り先（改行区切り）", placeholder="例：\nコンビニB\n〇〇駅改札")
    
    submitted = st.form_submit_button("捜索ルート・マップを生成")

if submitted:
    if not last_seen or not noticed_place:
        st.error("「最後に見た場所」と「気付いた場所」を入力してください。")
    else:
        spots = [s.strip() for s in routes.split("\n") if s.strip()]
        
        st.subheader("🎯 優先捜索ルート")
        
        st.error(f"**【優先度：最高】1. {last_seen}**\n\n置き忘れの可能性が最も高いエリアです。店舗への電話確認を優先してください。")
        
        for i, spot in enumerate(spots, 2):
            st.warning(f"**【優先度：高】{i}. {spot}**\n\nポケットの出し入れや会計が発生したポイントです。")
            
        st.info(f"**【優先度：中】{len(spots)+2}. {last_seen} 〜 {noticed_place} の移動ルート**\n\n徒歩・公共交通機関での落とし物の可能性があります。")
        
        # Google Maps自動検索リンク
        query = f"{last_seen} 周辺"
        maps_url = f"https://www.google.com/maps/search/{urllib.parse.quote(query)}"
        st.markdown(f"👉 [Googleマップで 「{last_seen}」 周辺を確認する]({maps_url})")