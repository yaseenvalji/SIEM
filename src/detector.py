import json
from datetime import datetime


class SuspiciousActivityDetector:
    def __init__(self, config_file='config/detection_rules.json'):
        self.config = self._load_config(config_file)
        self.anomalies = []

    def _load_config(self, config_file):
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_config()

    def _get_default_config(self):
        return {
            'failed_login_threshold': 5,
            'failed_login_window': 300,
            'blacklisted_ips': [],
            'business_hours': {
                'start': 9,
                'end': 17
            }
        }

    def detect_anomalies(self, parsed_logs):
        self.anomalies = []

        for log in parsed_logs:
            if self._is_failed_login(log):
                self.anomalies.append({
                    'type': 'Repeated Failed Login',
                    'log': log,
                    'reason': 'Failed login attempt detected'
                })

            if self._is_blacklisted_ip(log):
                self.anomalies.append({
                    'type': 'Access from Blacklisted IP',
                    'log': log,
                    'reason': 'IP address is blacklisted'
                })

            if self._is_out_of_hours(log):
                self.anomalies.append({
                    'type': 'Out of Business Hours Access',
                    'log': log,
                    'reason': 'Access detected outside business hours'
                })

        return self.anomalies

    def _is_failed_login(self, log):
        failed_login_keywords = ['failed', 'failure', 'denied', 'error', 'invalid', '401', '403']
        event_type = str(log.get('event_type', '')).lower()
        raw_line = str(log.get('raw_line', '')).lower()

        return any(keyword in event_type or keyword in raw_line for keyword in failed_login_keywords)

    def _is_blacklisted_ip(self, log):
        ip = log.get('ip_address')
        if not ip:
            return False

        blacklist = self.config.get('blacklisted_ips', [])
        return ip in blacklist

    def _is_out_of_hours(self, log):
        timestamp = log.get('timestamp')
        if not timestamp:
            return False

        try:
            for fmt in ['%d/%b/%Y:%H:%M:%S', '%Y-%m-%d %H:%M:%S', '%b %d %H:%M:%S']:
                try:
                    dt = datetime.strptime(timestamp, fmt)
                    hour = dt.hour

                    business_start = self.config.get('business_hours', {}).get('start', 9)
                    business_end = self.config.get('business_hours', {}).get('end', 17)

                    return hour < business_start or hour >= business_end
                except ValueError:
                    continue

            return False
        except Exception:
            return False

    def get_anomalies(self):
        return self.anomalies

    def set_blacklist(self, ips):
        self.config['blacklisted_ips'] = ips

    def set_business_hours(self, start, end):
        self.config['business_hours'] = {'start': start, 'end': end}