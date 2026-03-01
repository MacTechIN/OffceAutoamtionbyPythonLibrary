import os
import sys

# 프로젝트 루트를 라이브러리 경로로 추가 (lib 폴더 내 라이브러리 참조)
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from lib.file_manager import check_existence

# 1. 존재하는 경로 확인 (우리가 이미 만든 폴더)
print("--- [테스트 1: 존재하는 폴더 확인] ---")
check_existence("/Users/sl/Workspace/17.Automation/Office_Automation_Python/myStudy")

# 2. 존재하지 않는 파일 확인
print("\n--- [테스트 2: 존재하지 않는 파일 확인] ---")
check_existence("non_existent_file.txt")

# 3. 존재하지 않는 폴더 확인
print("\n--- [테스트 3: 존재하지 않는 폴더 확인] ---")
check_existence("fake_directory/")

# 4. 새로 만든 Book 폴더 확인 (사용자 요청 실습)
print("\n--- [테스트 4: 새로 만든 Book 폴더 확인] ---")
from lib.file_manager import confirm_folder_status
book_path = "/Users/sl/Workspace/17.Automation/Office_Automation_Python/myStudy/Book"
confirm_folder_status(book_path)
