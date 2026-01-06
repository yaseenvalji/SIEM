import unittest
import json
import tempfile
import os
from pathlib import Path

import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from log_ingestion import LogIngestion


class TestLogIngestion(unittest.TestCase):
    def setUp(self):
        self.ingestion = LogIngestion()
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)

    def test_ingest_plaintext_log(self):
        log_file = os.path.join(self.temp_dir, 'test.log')
        with open(log_file, 'w') as f:
            f.write('192.168.1.1 - - [25/Jan/2025:10:00:00] "GET / HTTP/1.1" 200\n')
            f.write('192.168.1.2 - - [25/Jan/2025:10:01:00] "POST / HTTP/1.1" 401\n')

        count = self.ingestion.ingest_from_file(log_file)
        self.assertEqual(count, 2)
        self.assertEqual(len(self.ingestion.get_logs()), 2)

    def test_ingest_json_log(self):
        log_file = os.path.join(self.temp_dir, 'test.json')
        test_data = [
            {'timestamp': '2025-01-25', 'ip_address': '192.168.1.1', 'event': 'login'},
            {'timestamp': '2025-01-25', 'ip_address': '192.168.1.2', 'event': 'logout'}
        ]

        with open(log_file, 'w') as f:
            json.dump(test_data, f)

        count = self.ingestion.ingest_from_file(log_file)
        self.assertEqual(count, 2)

    def test_unsupported_format(self):
        log_file = os.path.join(self.temp_dir, 'test.xyz')
        with open(log_file, 'w') as f:
            f.write('some data')

        with self.assertRaises(ValueError):
            self.ingestion.ingest_from_file(log_file)

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            self.ingestion.ingest_from_file('/nonexistent/file.log')

    def test_clear_logs(self):
        log_file = os.path.join(self.temp_dir, 'test.log')
        with open(log_file, 'w') as f:
            f.write('test log entry\n')

        self.ingestion.ingest_from_file(log_file)
        self.assertGreater(len(self.ingestion.get_logs()), 0)

        self.ingestion.clear_logs()
        self.assertEqual(len(self.ingestion.get_logs()), 0)


if __name__ == '__main__':
    unittest.main()