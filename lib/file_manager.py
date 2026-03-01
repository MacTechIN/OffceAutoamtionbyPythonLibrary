import os
import shutil

def check_existence(path: str) -> bool:
    """
    폴더나 파일의 존재 여부를 확인하고, 없을 경우 메시지를 출력합니다.
    """
    if os.path.exists(path):
        return True
    
    # 대상이 폴더인지 파일인지 구분하여 '없음' 메시지 출력
    if path.endswith('/') or os.path.isdir(path):
        print(f"'{path}' : 폴더 없음")
    else:
        print(f"'{path}' : 파일 없음")
    
    return False


def confirm_folder_status(path: str) -> str:
    """
    폴더의 존재 여부를 확인하고 '폴더 있음'/'폴더 없음'을 출력합니다.
    """
    if os.path.exists(path):
        status = "폴더 있음"
    else:
        status = "폴더 없음"
    
    print(status)
    return status


def copy_file(src: str, dst: str) -> bool:
    """
    은유: "서류를 복사기(copy)에 넣고 새로운 봉투(dst)에 담는 과정"입니다.
    
    Args:
        src (str): 원본 파일 경로
        dst (str): 복사될 대상 경로
    """
    if not os.path.exists(src):
        print(f"원본 '{src}' : 파일 없음 (복사 실패)")
        return False
    
    try:
        shutil.copy(src, dst)
        print(f"'{src}' -> '{dst}' : 복사 완료")
        return True
    except Exception as e:
        print(f"복사 중 오류 발생: {e}")
        return False


def move_file(src: str, dst: str) -> bool:
    """
    은유: "내 책상에 있던 서류를 옆 사무실(dst)로 완전히 옮기는(move) 과정"입니다.
    """
    if not os.path.exists(src):
        print(f"이동할 '{src}' : 파일 없음 (이동 실패)")
        return False
    
    try:
        # 목적지 폴더가 없으면 생성
        dst_dir = os.path.dirname(dst)
        if dst_dir and not os.path.exists(dst_dir):
            os.makedirs(dst_dir, exist_ok=True)
            print(f"'{dst_dir}' : 새 폴더 생성")

        # shutil.move 시도
        shutil.move(src, dst)
        print(f"'{src}' -> '{dst}' : 이동 완료")
        return True
    except Exception as e:
        # 권한 문제 등으로 move가 실패할 경우 copy + remove 시도
        try:
            shutil.copy(src, dst)
            os.remove(src)
            print(f"'{src}' -> '{dst}' : 이동 완료 (복사 후 원본 삭제 방식)")
            return True
        except Exception as retry_e:
            print(f"이동 중 최종 실패: {retry_e}")
            return False


def remove_item(path: str) -> bool:
    """
    은유: "불필요한 서류를 파쇄기(remove)에 넣거나, 빈 박스(rmdir)를 치우는 과정"입니다.
    """
    if not os.path.exists(path):
        print(f"'{path}' : 이미 존재하지 않음 (삭제 완료 상태)")
        return True
    
    try:
        if os.path.isdir(path):
            os.rmdir(path)
            print(f"'{path}' : 폴더 삭제 완료")
        else:
            os.remove(path)
            print(f"'{path}' : 파일 삭제 완료")
        return True
    except Exception as e:
        print(f"삭제 중 오류 발생: {e}")
        return False


def read_text_file(path: str):
    """
    텍스트 파일을 읽어 내용을 반환합니다. (은유: '서류 내용을 소리 내어 읽기')
    """
    if not os.path.exists(path):
        # print(f"'{path}' : 읽으려는 파일이 존재하지 않습니다.")
        return None
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            return content
    except Exception as e:
        print(f"파일 읽기 중 오류 발생: {e}")
        return None


def write_text_file(path: str, content: str, mode='w'):
    """
    텍스트 파일에 내용을 씁니다. (은유: '서류에 연필로 내용을 적기')
    mode 'w': 새로 쓰기 (기존 내용 삭제)
    mode 'a': 이어 쓰기 (기존 내용 뒤에 추가)
    """
    try:
        # 목적지 폴더가 없으면 생성
        dst_dir = os.path.dirname(path)
        if dst_dir and not os.path.exists(dst_dir):
            os.makedirs(dst_dir, exist_ok=True)
            
        with open(path, mode, encoding='utf-8') as f:
            f.write(content)
        
        # action = "전체 쓰기" if mode == 'w' else "이어 쓰기"
        # print(f"'{path}' : {action} 완료")
        return True
    except Exception as e:
        print(f"파일 쓰기 중 오류 발생: {e}")
        return False


import csv

def read_csv_file(path: str, encoding='utf-8', as_dict=False):
    """
    CSV 파일을 읽어 데이터를 반환합니다. (은유: '격자무늬 서류함의 데이터 읽기')
    as_dict=True 면 딕셔너리 리스트로, False 면 단순 리스트의 리스트로 반환합니다.
    """
    if not os.path.exists(path):
        return None
    
    try:
        with open(path, 'r', encoding=encoding) as f:
            if as_dict:
                reader = csv.DictReader(f)
                return [row for row in reader]
            else:
                reader = csv.reader(f)
                return [row for row in reader]
    except Exception as e:
        print(f"CSV 읽기 중 오류 발생: {e}")
        return None


def write_csv_file(path: str, data: list, encoding='utf-8', newline=''):
    """
    데이터를 CSV 파일로 저장합니다. (은유: '표 양식에 맞춰 서류 작성하기')
    data는 리스트의 리스트(rows) 형태여야 합니다.
    """
    try:
        dst_dir = os.path.dirname(path)
        if dst_dir and not os.path.exists(dst_dir):
            os.makedirs(dst_dir, exist_ok=True)
            
        with open(path, 'w', encoding=encoding, newline=newline) as f:
            writer = csv.writer(f)
            writer.writerows(data)
        return True
    except Exception as e:
        print(f"CSV 쓰기 중 오류 발생: {e}")
        return False
