from flask import Flask, render_template, request
from ai import correct_text

app = Flask(__name__)

# 메인 페이지 라우트
@app.route("/", methods=["GET", "POST"])
def index():
    # 초기값을 None으로 설정하여 조건 판단을 단순화
    data = {
        "original_text": "",
        "corrected": None,
        "natural": None,
        "explanation": None,
        "selected_tone": "전문적인"
    }

    if request.method == "POST":
        # 사용자가 폼에 입력한 텍스트 가져오기
        data["original_text"] = request.form.get("original_text", "").strip()
        data["selected_tone"] = request.form.get("tone", "전문적인")

        if data["original_text"]:
            # AI 교정 함수 호출 (톤 전달)
            result = correct_text(data["original_text"], data["selected_tone"])
            data["corrected"] = result.get("corrected_sentence")
            data["natural"] = result.get("natural_sentence")
            data["explanation"] = result.get("explanation")

    return render_template("index.html", **data)

if __name__ == "__main__":
    # 앱을 실행할 때 개발 모드로 실행합니다.
    app.run(debug=True)
