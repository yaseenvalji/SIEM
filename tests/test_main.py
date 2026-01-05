import unittest
import tempfile
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import read_log_file


class TestLogReading(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)
    
    def test_read_valid_log_file(self):
        log_file = os.path.join(self.temp_dir, 'test.log')
        with open(log_file, 'w') as f:
            f.write('Log entry 1\n')
            f.write('Log entry 2\n')
        
        logs = read_log_file(log_file)
        self.assertEqual(len(logs), 2)
        self.assertEqual(logs[0], 'Log entry 1')
    
    def test_read_nonexistent_file(self):
        logs = read_log_file('/nonexistent/file.log')
        self.assertEqual(logs, [])


if __name__ == '__main__':
    unittest.main()
