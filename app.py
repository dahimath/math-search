import streamlit as st
from youtubesearchpython import VideosSearch

# 웹페이지 제목
st.title("🎯 수학 기출문제 풀이 검색기")
st.write("학년, 연도, 월, 문제 번호를 선택하면 진짜 유튜브 영상을 찾아드려요!")

# 1. UI 배치 (학년, 연도, 월 순서)
col1, col2, col3 = st.columns(3)

with col1:
    grade = st.selectbox("🎓 학년", ["고1", "고2", "고3"])

with col2:
    years = [f"{y}년" for y in range(2026, 2015, -1)]
    year = st.selectbox("📅 시행연도", years)

with col3:
    if grade == "고3":
        month_options = ["3월", "4월", "6월", "7월", "9월", "10월", "11월"]
    else:
        month_options = ["3월", "6월", "9월", "11월"]
    month = st.selectbox("🗓️ 월", month_options)

# 2. 문제 번호 입력창
question_num = st.text_input("📝 문제 번호를 입력하세요 (예: 28)", "")

# 3. 진짜 유튜브 영상 검색 버튼!
if st.button("유튜브 영상 진짜로 검색! 🚀"):
    if question_num:
        search_query = f"{year} {month} {grade} 수학 {question_num}번"
        st.info(f"🔍 [{search_query}] 유튜브에서 영상을 찾고 있습니다...")

        try:
            # 🌟 변경점 1: 영상을 6개까지 넉넉하게 찾아오기!
            videosSearch = VideosSearch(search_query, limit=6)
            results = videosSearch.result()['result']

            st.success("🎉 총 6개의 영상을 찾았습니다! 한눈에 비교해 보세요.")
            
            # 🌟 변경점 2: 화면을 2칸(바둑판)으로 나누기!
            grid_cols = st.columns(2)
            
            for i, video in enumerate(results):
                title = video['title']
                link = video['link']
                thumbnail = video['thumbnails'][0]['url']
                channel = video['channel']['name']

                # 왼쪽(0), 오른쪽(1) 칸에 번갈아 가며 쏙쏙 넣기!
                with grid_cols[i % 2]:
                    # 썸네일 크기를 칸 너비에 딱 맞게 자동 조절
                    st.image(thumbnail, use_container_width=True) 
                    st.markdown(f"**[{title}]({link})**")
                    st.write(f"📺 채널: {channel}")
                    st.write("---") # 깔끔한 구분선

        except Exception as e:
            st.error("앗, 검색 중에 문제가 생겼어요. 잠시 후 다시 시도해 주세요! 😢")
            st.error(f"🚨 진짜 에러 원인: {e}")
    else:
        st.warning("앗! 문제 번호를 입력해 주세요. 😅")