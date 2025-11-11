import subprocess
import argparse

def convert_m3u8_to_wav(m3u8_url, output_filename):
    """
    M3U8 스트림을 16kHz 모노 WAV 파일로 변환합니다. (subprocess 사용)
    """
    print(f"\n--- 1. M3U8 스트림을 WAV로 변환 시작 ---")
    print(f"입력 URL: {m3u8_url}")
    
    command = [
        'ffmpeg',
        '-i', m3u8_url,
        '-acodec', 'pcm_s16le', # WAV 형식으로 인코딩
        '-ar', '16000',        # 샘플링 레이트 16kHz
        '-ac', '1',            # 모노 채널
        '-y',                  # 덮어쓰기 허용
        output_filename
    ]
    try:
        # ffmpeg 명령어를 직접 실행합니다.
        # capture_output=False로 설정하여 ffmpeg의 진행률이 실시간으로 콘솔에 표시되도록 합니다.
        subprocess.run(command, check=True, capture_output=False, text=True, encoding='utf-8')
        print(f"WAV 변환 완료: '{output_filename}'")
        return output_filename
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg 명령어 실행 중 오류 발생 (종료 코드: {e.returncode}):")
        print(f"FFmpeg stderr:\n{e.stderr}")
        return None
    except FileNotFoundError:
        print("오류: 'ffmpeg' 명령어를 찾을 수 없습니다. FFmpeg가 설치되어 있고 시스템 PATH에 등록되어 있는지 확인하세요.")
        return None
    except Exception as e:
        print(f"M3U8 변환 중 예상치 못한 오류 발생: {e}")
        return None

if __name__ == '__main__':
    # 이 스크립트를 직접 실행할 때 인자를 받아 테스트할 수 있도록 설정합니다.
    parser = argparse.ArgumentParser(description="M3U8 스트림을 WAV 파일로 변환합니다.")
    parser.add_argument("m3u8_url", help="변환할 M3U8 영상 URL")
    parser.add_argument("output_filename", help="저장할 WAV 파일 이름")
    args = parser.parse_args()

    print("--- Downloader 모듈 단독 실행 테스트 ---")
    
    # 함수 호출
    result_path = convert_m3u8_to_wav(args.m3u8_url, args.output_filename)

    if result_path:
        print(f"\n테스트 성공: 파일이 '{result_path}'에 저장되었습니다.")
    else:
        print("\n테스트 실패.")
