import unittest
import os
import json
import tempfile
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from detector import SuspiciousActivityDetector


class TestSuspiciousActivityDetector(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.config_file = os.path.join(self.temp_dir, 'config.json')

        config = {
            'failed_login_threshold': 5,
            'failed_login_window': 300,
            'blacklisted_ips': ['192.168.1.100', '10.0.0.50'],
            'business_hours': {'start': 9, 'end': 17}
        }

        with open(self.config_file, 'w') as f:
            json.dump(config, f)

        self.detector = SuspiciousActivityDetector(self.config_file)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)

    def test_detect_failed_login(self):
        logs = [
            {
                'timestamp': '2025-01-25 10:15:32',
                'ip_address': '192.168.1.1',
                'event_type': 'failed login',
                'user_id': 'admin',
                'source_file': 'auth.log',
                'raw_line': 'failed login attempt'
            }
        ]

        anomalies = self.detector.detect_anomalies(logs)
        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]['type'], 'Repeated Failed Login')

    def test_detect_blacklisted_ip(self):
        logs = [
            {
                'timestamp': '2025-01-25 10:15:32',
                'ip_address': '192.168.1.100',
                'event_type': 'login',
                'user_id': 'user1',
                'source_file': 'auth.log',
                'raw_line': 'login attempt'
            }
        ]

        anomalies = self.detector.detect_anomalies(logs)
        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]['type'], 'Access from Blacklisted IP')

    def test_detect_out_of_hours_access(self):
        logs = [
            {
                'timestamp': '25/Jan/2025:22:15:32',
                'ip_address': '192.168.1.1',
                'event_type': 'login',
                'user_id': 'user1',
                'source_file': 'auth.log',
                'raw_line': 'login at 22:15'
            }
        ]

        anomalies = self.detector.detect_anomalies(logs)
        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]['type'], 'Out of Business Hours Access')

    def test_no_anomalies(self):
        logs = [
            {
                'timestamp': '25/Jan/2025:10:15:32',
                'ip_address': '192.168.1.1',
                'event_type': 'login',
                'user_id': 'user1',
                'source_file': 'auth.log',
                'raw_line': 'normal login'
            }
        ]

        anomalies = self.detector.detect_anomalies(logs)
        self.assertEqual(len(anomalies), 0)

    def test_set_blacklist(self):
        new_blacklist = ['172.16.0.1', '172.16.0.2']
        self.detector.set_blacklist(new_blacklist)

        logs = [
            {
                'timestamp': '2025-01-25 10:15:32',
                'ip_address': '172.16.0.1',
                'event_type': 'login',
                'user_id': 'user1',
                'source_file': 'auth.log',
                'raw_line': 'login'
            }
        ]

        anomalies = self.detector.detect_anomalies(logs)
        self.assertEqual(len(anomalies), 1)


if __name__ == '__main__':
    unittest.main()