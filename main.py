import downloader
import transcriber
import summarizer
import os

def main():
    # --- 설정 ---
    m3u8_url = "https://tqozw4vr7987.edge.naverncp.com/hls/b6yd7gaFWdlIc3gQXQj~-Q__/b89b67da-1121-4681-bedc-fb0fdbb17e1b/mp4/b89b67da-1121-4681-bedc-fb0fdbb17e1b.mp4/index.m3u8"
    week = 11
    
    # 각 단계에서 생성될 파일 이름 정의
    audio_filename = "temp_audio.wav"
    transcribed_filename = "temp_transcribed.txt"
    summary_filename = f"{week}주차 영상 요약.txt"

    # --- 1. 영상 다운로드 및 변환 ---
    converted_audio_path = downloader.convert_m3u8_to_wav(m3u8_url, audio_filename)

    if not converted_audio_path:
        print("\n오디오 변환에 실패하여 프로세스를 중단합니다. 생성된 파일을 확인해주세요.")
        return

    # --- 2. 음성 인식 (Whisper) ---
    transcribed_file_path = transcriber.transcribe_audio(converted_audio_path, transcribed_filename)

    if not transcribed_file_path:
        print("\n음성 인식에 실패하여 프로세스를 중단합니다. 생성된 파일을 확인해주세요.")
        return
    
    # --- 3. 텍스트 요약 (Gemini) ---
    summary = summarizer.summarize_text(transcribed_file_path, summary_filename)

    if not summary:
        print("\n텍스트 요약에 실패했습니다. 생성된 파일을 확인해주세요.")
        return

    # --- 모든 단계가 성공했을 경우 ---
    print("\n--- 모든 작업이 성공적으로 완료되었습니다. ---")
    print(f"요약본이 '{summary_filename}' 파일에 저장되었습니다.")

    # --- 4. 임시 파일 삭제 ---
    print("\n--- 임시 파일 정리 ---")
    for temp_file in [audio_filename, transcribed_filename]:
        if os.path.exists(temp_file):
            try:
                os.remove(temp_file)
                print(f"임시 파일 '{temp_file}'을(를) 삭제했습니다.")
            except OSError as e:
                print(f"임시 파일 '{temp_file}' 삭제 중 오류 발생: {e}")

if __name__ == "__main__":
    main()
