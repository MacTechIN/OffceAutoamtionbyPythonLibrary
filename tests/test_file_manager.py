import unittest
import os
import sys

# 프로젝트 루트 폴더를 경로에 추가하여 lib 참조 가능하게 함
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from lib.file_manager import check_existence

class TestFileManager(unittest.TestCase):
    """
    이곳은 [함수 체험 학습장]입니다. 
    함수에 여러 입력을 넣어보며 어떻게 반응하는지 관찰해보세요!
    """
    
    def test_existing_dir_returns_true(self):
        """
        [학습 포인트 1] 실제 있는 경로를 주면 어떻게 될까?
        - 관찰: 아무런 경고 메시지 없이 True를 조용히 반환합니다.
        """
        current_dir = os.path.dirname(__file__)
        self.assertTrue(check_existence(current_dir))

    def test_non_existent_file_returns_false_and_prints(self):
        """
        [학습 포인트 2] 없는 파일 이름을 주면 어떻게 될까?
        - 관찰: "파일 없음"이라는 메시지를 출력하며 False를 반환합니다.
        """
        fake_path = "this_file_does_not_exist_987654321.txt"
        self.assertFalse(check_existence(fake_path))

    def test_non_existent_dir_returns_false_and_prints(self):
        """
        [학습 포인트 3] 없는 폴더 경로(/ 포함)를 주면 어떻게 될까?
        - 관찰: "폴더 없음"이라는 메시지를 출력하며 False를 반환합니다.
        """
        fake_path = "fake_folder_12345/"
        self.assertFalse(check_existence(fake_path))

if __name__ == '__main__':
    unittest.main()
