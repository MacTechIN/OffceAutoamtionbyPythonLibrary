import os
import sys

# 프로젝트 루트 경로를 sys.path에 추가하여 lib 폴더를 인식하게 함
base_path = os.path.dirname(os.path.abspath(__file__)) # .../myStudy/Chapter_1
project_root = os.path.dirname(os.path.dirname(base_path))
sys.path.append(project_root)

from lib.file_manager import read_text_file, write_text_file

# --- [Step 1] 테스트용 파일 만들기 ---
# 사진 예제와 동일한 내용으로 파일 생성
file_path = os.path.join(base_path, 'example.txt')
content_to_write = "첫 번째 파일 읽기!\n첫 번째 파일 읽기!\n첫 번째 파일 읽기!"

print("--- [Step 1] 파일 쓰기 실습 ---")
if write_text_file(file_path, content_to_write):
    print(f"'{file_path}' : 파일 생성 완료 (이미지 예제와 동일)")

# --- [Step 2] 파일 읽기 실습 ---
# 라이브러리의 read_text_file 함수를 사용하여 읽기
print("\n--- [Step 2] 파일 읽기 실습 (라이브러리 사용) ---")
read_content = read_text_file(file_path)

if read_content:
    print(read_content)

# --- [Step 3] 사진의 원본 코드 방식 (참고용) ---
print("\n--- [Step 3] 사진의 원본 코드 방식 (직접 open) ---")
# 1. 읽기 모드 'r', 2. 인코딩 방식 'utf-8'
file = open(file_path, 'r', encoding='utf-8')
content = file.read()
# 3. 파일 닫기
file.close()
# 4. 읽은 파일 내용 출력하기
print(content)
