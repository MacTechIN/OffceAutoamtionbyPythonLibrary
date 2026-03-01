import os
import sys

# 라이브러리 경로 추가
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from lib.file_manager import confirm_folder_status, copy_file, move_file, remove_item

# --- 실습용 환경 설정 ---
base_path = os.path.dirname(os.path.abspath(__file__)) # .../myStudy/Chapter_1
mystudy_path = os.path.dirname(base_path)              # .../myStudy
book_path = os.path.join(mystudy_path, 'Book')         # .../myStudy/Book

# Book 폴더가 없으면 생성 (실습 전제 조건)
if not os.path.exists(book_path):
    os.makedirs(book_path)
    print(f"'{book_path}' : 실습을 위해 폴더를 생성했습니다.")

practice_file = os.path.join(base_path, 'practice_memo.txt')
copied_file = os.path.join(base_path, 'practice_memo_copy.txt')
moved_file = os.path.join(book_path, 'practice_memo_moved.txt')

# 1. 실습용 테스트 파일 생성
with open(practice_file, 'w', encoding='utf-8') as f:
    f.write("이것은 라이브러리 테스트용 메모입니다.")

print("--- [Step 1] 폴더 존재 확인 실습 ---")
confirm_folder_status(book_path)

print("\n--- [Step 2] 파일 복사 실습 ---")
# 은유: 서류를 복사기로 복사해서 새로운 봉투에 담기
copy_file(practice_file, copied_file)

print("\n--- [Step 3] 파일 이동 실습 ---")
# 은유: 서류 뭉치를 Book 폴더(옆 사무실)로 옮기기
move_file(copied_file, moved_file)

print("\n--- [Step 4] 폴더/파일 삭제 실습 ---")
# 은유: 불필요한 서류 파쇄하기
# 1) 원본 메모 삭제
remove_item(practice_file)
# 2) 이동된 메모 삭제 (확인을 위해 잠시 유지하거나 바로 삭제 가능)
# remove_item(moved_file)

print("\n--- 실습 완료! ---")
