import openai
import os

# API 키 입력 (최초 1회 설정 또는 환경 변수 권장)
api_key = input("OpenAI API 키를 입력하세요: ")
client = openai.OpenAI(api_key=api_key)

question = input("\n질문: ")

# 1. 1차 생성
first_response = client.chat.completions.create(
    model="gpt-4-turbo", # 또는 gpt-4o-mini
    messages=[{"role": "user", "content": question}]
)
answer = first_response.choices[0].message.content

# 2. 2차 검증 (역산 로직 강화 및 신뢰도 산정)
verify_prompt = f"""
당신은 AI 답변을 검증하는 판사입니다. 다음 답변의 근거를 역추적(Traceback)하여 신뢰도를 평가하세요.

[질문]: {question}
[답변]: {answer}

지시사항:
1. 답변 내용의 논리적 오류, 숫자, 자기모순, 근거 부족을 분석하십시오.
2. 분석 결과에 따라 신뢰도 점수(0~100%)를 산출하십시오.
3. 반드시 답변 맨 앞에 "[신뢰도: XX%]"를 적고, 그 뒤에 이유를 설명하십시오.
"""

verify_response = client.chat.completions.create(
    model="gpt-4-turbo",
    messages=[{"role": "user", "content": verify_prompt}]
)
verification = verify_response.choices[0].message.content

# 결과 출력
print("\n" + "="*30)
print(f"검증 결과:\n{verification}")
print("="*30)
print(f"\n최종 답변:\n{answer}")