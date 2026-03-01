import os

def check_existence(path: str) -> bool:
    """
    폴더나 파일의 존재 여부를 확인하고, 없을 경우 메시지를 출력합니다.
    
    Args:
        path (str): 확인할 대상의 전체 경로(파일 또는 폴더)
        
    Returns:
        bool: 존재할 경우 True, 존재하지 않을 경우 False
        
    Usage:
        if check_existence("/path/to/folder"):
            print("작업 시작!")
    """
    if os.path.exists(path):
        return True
    
    # 대상이 폴더인지 파일인지 구분하여 '없음' 메시지 출력
    if path.endswith('/') or os.path.isdir(path):
        print(f"'{path}' : 폴더 없음")
    else:
        # 경로에 확장자가 포함되어 있거나 일반적인 파일 패턴일 경우
        print(f"'{path}' : 파일 없음")
    
    return False


def confirm_folder_status(path: str) -> str:
    """
    폴더의 존재 여부를 확인하고, 도서 예제와 동일하게 메시지를 반환/출력합니다.
    
    은유: "초인종을 눌러서 안에 사람이 있는지(폴더 있음) 없는지(폴더 없음) 확인하는 과정"입니다.
    
    Args:
        path (str): 확인할 폴더 경로
        
    Returns:
        str: '폴더 있음' 또는 '폴더 없음'
    """
    if os.path.exists(path):
        status = "폴더 있음"
    else:
        status = "폴더 없음"
    
    print(status)
    return status
