import unittest
import os
import sys

# 프로젝트 루트 폴더를 경로에 추가하여 lib 참조 가능하게 함
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from lib.file_manager import check_existence

class TestFileManager(unittest.TestCase):
    """
    파일 관리 라이브러리(file_manager)의 품질을 검사하는 테스트 모둠입니다.
    """
    
    def test_existing_dir_returns_true(self):
        """실제로 존재하는 폴더일 때 True를 반환하는지 검사"""
        current_dir = os.path.dirname(__file__)
        self.assertTrue(check_existence(current_dir))

    def test_non_existent_file_returns_false_and_prints(self):
        """존재하지 않는 파일일 때 False를 반환하는지 검사"""
        fake_path = "this_file_does_not_exist_987654321.txt"
        self.assertFalse(check_existence(fake_path))

    def test_non_existent_dir_returns_false_and_prints(self):
        """존재하지 않는 폴더(/ 포함)일 때 False를 반환하는지 검사"""
        fake_path = "fake_folder_12345/"
        self.assertFalse(check_existence(fake_path))

if __name__ == '__main__':
    unittest.main()
