# 영상 요약 프로그램

M3U8 형식의 영상 스트림을 다운로드하여 음성을 추출하고, 텍스트로 변환한 뒤, 최종적으로 내용을 요약해주는 프로그램입니다.

## 주요 기능

- **영상 다운로드 및 변환**: M3U8 URL로부터 영상을 다운로드하고 `ffmpeg`을 이용해 오디오(WAV) 파일로 변환합니다.
- **음성 인식**: OpenAI의 `Whisper` 모델을 사용하여 오디오를 텍스트로 변환합니다.
- **텍스트 요약**: Google의 `Gemini` 모델을 사용하여 변환된 텍스트를 요약합니다.
- **모듈화**: 다운로드, 음성 인식, 요약 기능이 각각의 파일로 모듈화되어 있어 개별 테스트 및 수정이 용이합니다.

## 사전 준비 사항

이 프로그램을 사용하기 위해 다음 항목들이 시스템에 설치 또는 준비되어 있어야 합니다.

1.  **Python 3**: 파이썬 3.x 버전이 설치되어 있어야 합니다.
2.  **FFmpeg**: 영상 및 오디오 처리를 위해 FFmpeg가 필요합니다.
    - **Windows**: FFmpeg 공식 홈페이지에서 다운로드 후, `bin` 폴더를 시스템 환경 변수 `Path`에 추가해야 합니다.
    - **macOS**: Homebrew를 사용하여 설치할 수 있습니다. (`brew install ffmpeg`)
    - **Linux**: 각 배포판의 패키지 매니저를 사용해 설치할 수 있습니다. (`sudo apt-get install ffmpeg`)
3.  **Google Gemini API 키**: 텍스트 요약 기능을 위해 Gemini API 키가 필요합니다.
    - Google AI for Developers에서 API 키를 발급받을 수 있습니다.

## 설치 방법

1.  **프로젝트 파일 다운로드**
    모든 `.py` 파일을 하나의 디렉터리에 다운로드합니다.

2.  **필요한 파이썬 패키지 설치**
    터미널 또는 명령 프롬프트를 열고 프로젝트 디렉터리로 이동한 후, 아래 명령어를 실행하여 필요한 라이브러리를 설치합니다.

    ```bash
    pip install -r requirements.txt
    ```
    > `requirements.txt` 파일에는 다음 패키지들이 포함되어 있습니다:
    > - `openai-whisper`
    > - `torch`
    > - `google-generativeai`

3.  **Gemini API 키 환경 변수 설정**
    발급받은 Gemini API 키를 시스템의 환경 변수로 설정해야 합니다.

    - **Windows (명령 프롬프트)**:
      ```cmd
      setx GEMINI_API_KEY "YOUR_API_KEY"
      ```
      (명령 프롬프트를 재시작해야 적용됩니다.)

    - **macOS / Linux**:
      ```bash
      export GEMINI_API_KEY="YOUR_API_KEY"
      ```
      (터미널을 재시작하면 초기화되므로, 영구적으로 적용하려면 `~/.bashrc`, `~/.zshrc` 등의 쉘 설정 파일에 위 라인을 추가하세요.)

## 사용 방법

`main.py` 파일은 명령줄 인터페이스(CLI) 환경에서 전체 프로세스를 실행합니다.

1.  `main.py` 파일을 열어 `m3u8_url`과 `week` 변수의 값을 직접 수정합니다.
2.  터미널에서 아래 명령어를 실행합니다.

    ```bash
    python main.py
    ```
3.  실행이 완료되면 `{주차}주차 영상 요약.txt` 파일에 최종 요약본이 저장됩니다.

## 각 파이썬 파일별 개별 실행 방법 (테스트용)

각 모듈은 독립적으로 실행하여 기능을 테스트할 수 있습니다.

### 1. `downloader.py`

M3U8 스트림을 WAV 파일로 변환합니다.

```bash
# 사용법: python downloader.py [M3U8_URL] [저장할_WAV_파일명]
python downloader.py "https://example.com/video.m3u8" "output.wav"
```

### 2. `transcriber.py`

오디오 파일을 텍스트로 변환합니다. (Whisper 모델 로드에 시간이 걸릴 수 있습니다.)

```bash
# 사용법: python transcriber.py [오디오_파일_경로] [저장할_TXT_파일명]
python transcriber.py "output.wav" "transcribed.txt"
```

### 3. `summarizer.py`

텍스트 파일을 Gemini를 이용해 요약합니다. (`GEMINI_API_KEY` 환경 변수 설정 필수)

```bash
# 사용법: python summarizer.py [입력_텍스트_파일] [저장할_요약_파일명]
python summarizer.py "transcribed.txt" "summary.txt"
```

## 파일 설명

- `main.py`: 메인 실행 스크립트입니다. (CLI)
- `downloader.py`: M3U8 영상 다운로드 및 WAV 변환 모듈입니다.
- `transcriber.py`: Whisper를 이용한 음성 인식 모듈입니다.
- `summarizer.py`: Gemini를 이용한 텍스트 요약 모듈입니다.
- `requirements.txt`: 설치가 필요한 파이썬 패키지 목록입니다.
