import unittest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from parser import LogParser


class TestLogParser(unittest.TestCase):
    def setUp(self):
        self.parser = LogParser()

    def test_parse_web_server_log(self):
        raw_logs = [
            {
                'raw_line': '192.168.1.1 - - [25/Jan/2025:10:15:32 +0000] "GET /index.html HTTP/1.1" 200',
                'source_file': 'web_server.log'
            }
        ]

        parsed = self.parser.parse_logs(raw_logs)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0]['ip_address'], '192.168.1.1')
        self.assertEqual(parsed[0]['event_type'], 'GET')

    def test_parse_json_log(self):
        raw_logs = [
            {
                'timestamp': '2025-01-25 10:15:32',
                'ip_address': '192.168.1.1',
                'event_type': 'login',
                'user': 'admin',
                'source_file': 'auth.json'
            }
        ]

        parsed = self.parser.parse_logs(raw_logs)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0]['ip_address'], '192.168.1.1')
        self.assertEqual(parsed[0]['user_id'], 'admin')
        self.assertEqual(parsed[0]['log_format'], 'json')

    def test_parse_unknown_format(self):
        raw_logs = [
            {
                'raw_line': 'some random text that doesnt match patterns',
                'source_file': 'unknown.log'
            }
        ]

        parsed = self.parser.parse_logs(raw_logs)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0]['event_type'], 'unknown')

    def test_get_parsed_logs(self):
        raw_logs = [
            {
                'raw_line': '192.168.1.1 - - [25/Jan/2025:10:15:32 +0000] "GET / HTTP/1.1" 200',
                'source_file': 'test.log'
            }
        ]

        self.parser.parse_logs(raw_logs)
        result = self.parser.get_parsed_logs()
        self.assertEqual(len(result), 1)


if __name__ == '__main__':
    unittest.main()