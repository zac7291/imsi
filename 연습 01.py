import streamlit as st

# 1. 채점 규칙 데이터베이스 (채점 로직)
RULES = {
    "Set 1": {
        "Q2": {
            "required_keywords": ["혼자", "집중", "모임", "사람", "함께"],
            "forbidden_keywords": ["어려운", "쉬운", "역전"], # 개념 혼동 방지
            "conclusion_target": ["사회적 촉진", "사회적 억제"]
        }
    },
    "Set 2": {
        "Q2": {
            "required_keywords": ["흐르는 물", "고여 있는 물", "위험", "감전"],
            "logic_connectors": ["때문에", "반면", "이와 달리"], # 논리적 흐름 필수
            "forbidden_keywords": ["번개", "스파크"], # 오개념 방지
            "conclusion_target": ["위험하지 않음"]
        }
    },
    "Set 3": {
        "Q2": {
            "required_keywords": ["감정", "철학", "경험", "범주", "가치"],
            "forbidden_keywords": ["완벽", "기계"], # 예술 본질과 대비되는 키워드
            "conclusion_target": ["예술", "어렵다"]
        }
    }
}

# 2. 채점 엔진 함수
def grade_answer(text, rules):
    score = 0
    feedback = []
    
    # 1. 키워드 검증
    found_keywords = [word for word in rules["required_keywords"] if word in text]
    if len(found_keywords) >= 3:
        score += 2
    else:
        feedback.append(f"핵심 키워드 부족: {rules['required_keywords']} 중 일부를 포함하세요.")

    # 2. 오개념 방지 (Forbidden Words)
    for forbidden in rules.get("forbidden_keywords", []):
        if forbidden in text:
            score -= 1
            feedback.append(f"주의: 부적절한 개념 사용 ('{forbidden}')")

    # 3. 논리적 흐름 검증 (필요 시)
    if "logic_connectors" in rules:
        if any(conn in text for conn in rules["logic_connectors"]):
            score += 1
        else:
            feedback.append("논리적 연결어(때문에, 반면 등)가 부족합니다.")

    # 4. 결론 방향 확인
    if any(target in text for target in rules["conclusion_target"]):
        score += 1
    else:
        feedback.append("결론적 의미(예: 예술 여부, 위험 여부 등)가 명확하지 않습니다.")
        
    return max(0, score), feedback

# 3. Streamlit UI
st.title("📝 서논술형 문항 자동 채점 시스템")

selected_set = st.sidebar.selectbox("문항 세트 선택", ["Set 1", "Set 2", "Set 3"])
st.subheader(f"답안 작성 연습: {selected_set}")

# 문제 입력
answer_q2 = st.text_area("서논술형 2번 답안 작성 (설명문)")

if st.button("채점하기"):
    if answer_q2:
        rules = RULES[selected_set]["Q2"]
        score, feedback = grade_answer(answer_q2, rules)
        
        st.write(f"### 예상 점수: {score}점")
        if feedback:
            st.write("### 피드백:")
            for f in feedback:
                st.warning(f)
        else:
            st.success("완벽한 답안입니다!")
    else:
        st.error("답안을 입력해주세요.")

# 4. 모범 답안 가이드 (선택지별 제시)
with st.expander("💡 선택지별 모범 답안 예시 확인"):
    st.write(f"**{selected_set} 문항 가이드**")
    st.write("- 답안의 논리적 흐름이 중요합니다.")
    st.write("- 설명 방법(정의, 인과, 비교 등) 명칭을 반드시 괄호에 표기하세요.")