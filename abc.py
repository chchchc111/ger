# app.py
import streamlit as st

SONGS = [
    {
        "title": "Bohemian Rhapsody",
        "artist": "Queen",
        "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
        "cover": "http://p2.music.126.net/Uo4LZ1Zm3Tghhx9PPwE_rQ==/109951168243051543.jpg?param=130y130"
    },
    {
        "title": "Shape of You",
        "artist": "Ed Sheeran",
        "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
        "cover": "http://p1.music.126.net/o7MDNAZR3HD1YAWqX5HLQg==/109951170065775969.jpg?param=130y130"
    },
    {
        "title": "Blinding Lights",
        "artist": "The Weeknd",
        "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
        "cover": "http://p1.music.126.net/8dJidkWj4p6etdQ9FD0U_A==/109951168473523798.jpg?param=130y130"
    }
]

# ---------- 会话 ----------
if "idx" not in st.session_state:
    st.session_state.idx = 0

# ---------- 页面 ----------
st.set_page_config(page_title="简易音乐播放器", layout="centered")
st.markdown("## 简易音乐播放器")

song = SONGS[st.session_state.idx]

# 1. 专辑封面（随歌切换）
st.image(song["cover"], width=300)

# 2. 歌曲信息
st.markdown(f'**{song["title"]}**')
st.caption(f'歌手：{song["artist"]}')

# 3. 上一首 | 下一首
c1, c2 = st.columns(2)
with c1:
    if st.button("⏮️ 上一首", use_container_width=True):
        st.session_state.idx = (st.session_state.idx - 1) % len(SONGS)
        st.rerun()
with c2:
    if st.button("⏭️ 下一首", use_container_width=True):
        st.session_state.idx = (st.session_state.idx + 1) % len(SONGS)
        st.rerun()

# 4. 原生播放器（重新加载即自动播放新歌）
audio_html = f"""
<audio controls autoplay style="width:100%">
  <source src="{song['url']}" type="audio/mpeg">
  您的浏览器不支持 audio 元素。
</audio>
"""
st.components.v1.html(audio_html, height=60)

# 5. 歌曲列表
st.markdown("---")
st.markdown("**歌曲列表**")
for i, s in enumerate(SONGS):
    if st.button(f"{i+1}. {s['title']} - {s['artist']}", key=f"song_{i}"):
        st.session_state.idx = i
        st.rerun()
