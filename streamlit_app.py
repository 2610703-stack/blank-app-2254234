import streamlit as st

# 웹 앱의 제목 설정
st.title("🎡 놀이기구 탑승 가능 여부 확인기")
st.write("키를 입력하시면 탑승 가능 여부를 알려드립니다.")

# 구분선
st.divider()

# 기존 height = int(input("키: ")) 를 스트림릿 위젯으로 변경
# 기본값(value)은 130으로 설정했습니다.
height = st.number_input("키(cm)를 입력하세요:", min_value=0, max_value=250, value=130, step=1)

# 원본 코드의 조건문 로직 그대로 유지
if height < 100:
    st.error("🚫 탑승 불가")
elif 100 <= height < 130:
    st.warning("⚠️ 보호자 동행 시 탑승 가능")
elif 130 <= height < 195:
    st.success("✅ 탑승 가능")
else:
    st.error("🚫 탑승 불가 (신장 제한 초과)")