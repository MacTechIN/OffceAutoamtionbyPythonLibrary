import os
import sys

# 프로젝트 루트 경로를 sys.path에 추가
base_path = os.path.dirname(os.path.abspath(__file__)) 
project_root = os.path.dirname(os.path.dirname(base_path))
sys.path.append(project_root)

from lib.file_manager import read_csv_file, write_csv_file

# --- [Step 1] CSV 파일 쓰기 실습 ---
csv_path = os.path.join(base_path, 'example.csv')
header = ['이름', '나이', '직업']
data = [
    header,
    ['박은영', 30, '엔지니어'],
    ['김세빛', 25, '디자이너'],
    ['안희수', 35, '의사'],
    ['정현욱', 40, '선생님'],
    ['강찬영', 22, '학생']
]

print("--- [Step 1] CSV 파일 쓰기 실습 ---")
# 맥/리눅스 환경이므로 utf-8 사용 (도서 예제는 Windows 기준 cp949)
if write_csv_file(csv_path, data, encoding='utf-8'):
    print(f"'{csv_path}' : CSV 파일 저장 완료")

# --- [Step 2] CSV 파일 읽기 실습 (리스트 형태) ---
print("\n--- [Step 2] CSV 읽기 (리스트 방식) ---")
rows = read_csv_file(csv_path, encoding='utf-8')
if rows:
    for row in rows:
        print(row)

# --- [Step 3] CSV 파일 읽기 실습 (딕셔너리 형태) ---
print("\n--- [Step 3] CSV 읽기 (딕셔너리 방식) ---")
dict_rows = read_csv_file(csv_path, encoding='utf-8', as_dict=True)
if dict_rows:
    for row in dict_rows:
        print(f"이름: {row['이름']}, 나이: {row['나이']}, 직업: {row['직업']}")
