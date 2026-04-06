# 글 교정 + 개선 AI 웹 서비스

이 프로젝트는 Flask와 OpenAI API를 사용해 사용자가 입력한 글을 교정하고, 더 자연스러운 문장과 수정 이유를 보여주는 간단한 웹 서비스입니다.

## 파일 구조

- `app.py`: Flask 애플리케이션 엔트리 포인트입니다.
- `ai.py`: OpenAI API를 호출하여 문장을 교정하는 기능을 담고 있습니다.
- `templates/index.html`: 사용자 인터페이스를 렌더링하는 HTML 템플릿입니다.
- `requirements.txt`: 필요한 Python 패키지 목록입니다.

## 설치 및 실행 방법

1. Python 설치
   - Python 3.10 이상을 설치합니다.

2. 가상 환경 생성 (권장)
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. 의존성 설치
   ```powershell
   pip install -r requirements.txt
   ```

4. OpenAI API 키 설정
   ```powershell
   $env:OPENAI_API_KEY = "ai_key"
   ```

5. 웹 서버 실행
   ```powershell
   python app.py
   ```

6. 브라우저에서 접속
   - `http://127.0.0.1:5000`

## 사용 방법

1. 입력창에 수정하고 싶은 문장을 작성합니다.
2. `교정하기` 버튼을 클릭합니다.
3. 화면에 아래 세 가지 결과가 표시됩니다.
   - 수정된 문장
   - 더 자연스러운 문장
   - 수정 이유 설명

## 주의 사항

**중요**: 이 웹 서비스는 Flask 서버를 통해 실행해야 합니다. `index.html` 파일을 브라우저에서 직접 열지 마세요. 템플릿 코드(`{{ }}`, `{% %}`)가 그대로 표시될 수 있습니다. 반드시 `python app.py`로 서버를 실행한 후 `http://127.0.0.1:5000`으로 접속하세요.

- OpenAI API 키는 외부에 유출하지 마세요.
- 무료 요금제의 경우 요청 수와 토큰 사용량에 제한이 있을 수 있습니다.
