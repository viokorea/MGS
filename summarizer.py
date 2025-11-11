from google import genai
import os
import argparse

def summarize_text(input_filename, output_filename):
    """
    주어진 텍스트 파일을 읽어 Gemini를 사용하여 요약하고 다른 파일에 저장합니다.
    """
    print("\n--- 3. 텍스트 요약 시작 (Gemini) ---")

    try:
        # 요약할 텍스트 파일을 읽어옵니다.
        with open(input_filename, "r", encoding="utf-8") as f:
            text_to_summarize = f.read()

        if not text_to_summarize:
            print(f"입력 파일 '{input_filename}'이 비어있어 요약을 건너뜁니다.")
            return None

        # Gemini 클라이언트 초기화
        # API 키가 환경 변수 'GEMINI_API_KEY'에 설정되어 있어야 합니다.
        client = genai.Client()

        # 요약 요청 프롬프트
        prompt = f"다음 텍스트는 강의 영상의 음성을 텍스트로 변환한 내용입니다. 해당 주차의 채플 내용 및 소감 및 성찰을 공백제외 300자 이상으로 요약해주세요.\n\n{text_to_summarize}"

        # Gemini 모델에 요약 요청
        response = client.models.generate_content(model='gemini-2.0-flash-001', contents=prompt)
        summary = response.text

        # 요약본을 파일에 저장
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(summary)
        
        print("--- 텍스트 요약 및 파일 저장 완료 ---")
        return summary

    except Exception as e:
        print(f"Gemini API 호출 또는 요약 중 오류 발생: {e}")
        print("GEMINI_API_KEY 환경 변수가 올바르게 설정되었는지 확인하세요.")
        return None

if __name__ == '__main__':
    # 이 스크립트를 직접 실행할 때 인자를 받아 테스트할 수 있도록 설정합니다.
    parser = argparse.ArgumentParser(description="텍스트 파일을 요약합니다.")
    parser.add_argument("input_filename", help="요약할 텍스트 파일 경로")
    parser.add_argument("output_filename", help="요약본을 저장할 파일 이름")
    args = parser.parse_args()

    print("--- Summarizer 모듈 단독 실행 테스트 ---")

    # 함수 호출
    summary = summarize_text(args.input_filename, args.output_filename)

    if summary:
        print(f"\n테스트 성공: 요약본이 '{args.output_filename}'에 저장되었습니다.")
    else:
        print("\n테스트 실패.")