import whisper
import torch
import argparse

# --- 모델 로드 (스크립트 시작 시 한 번만 실행) ---
model = None
try:
    print("Whisper 모델을 로드합니다... (base)")
    # 디바이스 설정 (CUDA 사용 가능하면 GPU, 아니면 CPU)
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    # 모델 불러오기
    model = whisper.load_model("base", device=device)
    print(f"모델 로드 완료. Device: {device}")
except Exception as e:
    print(f"Whisper 모델 로드 중 오류 발생: {e}")

def transcribe_audio(audio_path, output_filename):
    """
    주어진 오디오 파일을 텍스트로 변환하여 파일에 저장합니다.
    """
    if not model:
        print("Whisper 모델이 로드되지 않아 음성 인식을 진행할 수 없습니다.")
        return None

    print(f"\n--- 2. 음성 인식 시작 ---")
    print(f"입력 파일: {audio_path}")
    
    try:
        # verbose=True 옵션을 추가하여 변환 진행률을 실시간으로 확인합니다.
        # fp16은 CUDA 사용 시에만 True로 설정하여 속도를 높일 수 있습니다.
        fp16 = True if model.device.type == 'cuda' else False
        
        # 모델을 통해 음성 인식 수행
        result = model.transcribe(audio_path, fp16=fp16, language='ko', verbose=True)
        
        transcribed_text = result['text']

        # 변환된 텍스트를 파일에 저장
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(transcribed_text)
        
        print("\n--- 음성 인식 및 파일 저장 완료 ---")
        print(f"변환된 텍스트가 '{output_filename}' 파일에 저장되었습니다.")
        return output_filename
    except Exception as e:
        print(f"음성 인식 중 오류 발생: {e}")
        return None

if __name__ == '__main__':
    # 이 스크립트를 직접 실행할 때 인자를 받아 테스트할 수 있도록 설정합니다.
    parser = argparse.ArgumentParser(description="오디오 파일을 텍스트로 변환합니다.")
    parser.add_argument("audio_path", help="변환할 오디오 파일 경로 (예: .wav)")
    parser.add_argument("output_filename", help="저장할 텍스트 파일 이름")
    args = parser.parse_args()

    print("--- Transcriber 모듈 단독 실행 테스트 ---")

    # 함수 호출
    result_path = transcribe_audio(args.audio_path, args.output_filename)

    if result_path:
        print(f"\n테스트 성공: 텍스트가 '{result_path}'에 저장되었습니다.")
    else:
        print("\n테스트 실패.")