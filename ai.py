import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# .env 파일에서 환경 변수 로드
load_dotenv()

# OpenAI API 클라이언트 초기화
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY 환경 변수가 설정되어 있지 않습니다. "
        ".env 파일을 확인하거나 환경 변수를 설정 후 다시 실행해주세요."
    )

client = OpenAI(api_key=api_key)


def correct_text(text: str, tone: str = "전문적인") -> dict:
    """사용자가 입력한 텍스트를 OpenAI API로 교정하고 결과를 반환합니다."""
    tone_instructions = {
        "공손한": "공손하고 예의 바른 톤으로",
        "간단한": "간단하고 직설적인 톤으로",
        "전문적인": "전문적이고 객관적인 톤으로"
    }
    tone_instruction = tone_instructions.get(tone, "전문적이고 객관적인 톤으로")

    prompt = (
        f"다음 문장을 {tone_instruction} 교정하고, 더 자연스러운 문장, 수정 이유를 각각 3개 항목으로 나누어 "
        "JSON 형식으로 출력해 주세요. 출력 예시는 아래와 같습니다.\n\n"
        "{\n"
        "  \"corrected_sentence\": \"...\",\n"
        "  \"natural_sentence\": \"...\",\n"
        "  \"explanation\": \"...\"\n"
        "}\n\n"
        "아래 문장을 교정해 주세요:\n" + text
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "당신은 글 교정 전문가입니다."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.5,
        max_tokens=400,
    )

    # 모델 응답에서 텍스트만 추출합니다.
    answer = response.choices[0].message.content.strip()

    try:
        # 모델이 JSON을 정확히 반환한 경우 파싱합니다.
        parsed = json.loads(answer)
    except json.JSONDecodeError:
        # JSON 파싱에 실패하면 간단한 기본 형태로 반환합니다.
        parsed = {
            "corrected_sentence": "(AI 응답을 파싱하지 못했습니다.)",
            "natural_sentence": "(AI 응답을 파싱하지 못했습니다.)",
            "explanation": answer,
        }

    return parsed
