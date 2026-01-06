import re
from datetime import datetime


class LogParser:
    def __init__(self):
        self.parsed_logs = []

    def parse_logs(self, raw_logs):
        self.parsed_logs = []

        for log in raw_logs:
            if isinstance(log, dict) and 'raw_line' in log:
                parsed = self._parse_plaintext_log(log['raw_line'], log.get('source_file', 'unknown'))
            elif isinstance(log, dict):
                parsed = self._parse_json_log(log)
            else:
                continue

            if parsed:
                self.parsed_logs.append(parsed)

        return self.parsed_logs

    def _parse_plaintext_log(self, line, source_file):
        patterns = {
            'web_server': r'^(\d+\.\d+\.\d+\.\d+).*?\[(\d{2}/\w+/\d{4}:\d{2}:\d{2}:\d{2})[^\]]*\].*?"(\w+)',
            'system': r'(\w+ +\d+ \d{2}:\d{2}:\d{2}).*?(\w+)\[(\d+)\]:\s*(.*)',
            'auth': r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}).*?(\w+).*?user=(\w+).*?from\s*(\d+\.\d+\.\d+\.\d+)',
        }

        for log_type, pattern in patterns.items():
            match = re.search(pattern, line)
            if match:
                return self._normalize_log(match, log_type, source_file, line)

        return {
            'timestamp': None,
            'ip_address': None,
            'event_type': 'unknown',
            'user_id': None,
            'raw_line': line,
            'source_file': source_file,
            'log_format': 'plaintext'
        }

    def _parse_json_log(self, log_dict):
        parsed = {
            'timestamp': log_dict.get('timestamp') or log_dict.get('time') or log_dict.get('date'),
            'ip_address': log_dict.get('ip_address') or log_dict.get('ip') or log_dict.get('client_ip'),
            'event_type': log_dict.get('event_type') or log_dict.get('type') or log_dict.get('action'),
            'user_id': log_dict.get('user_id') or log_dict.get('user') or log_dict.get('username'),
            'raw_line': str(log_dict),
            'source_file': log_dict.get('source_file', 'json_input'),
            'log_format': 'json'
        }

        return parsed

    def _normalize_log(self, match, log_type, source_file, raw_line):
        groups = match.groups()

        if log_type == 'web_server':
            timestamp, ip, event_type = groups[1], groups[0], groups[2]
        elif log_type == 'system':
            timestamp, process, pid, event_type = groups
            ip = None
        elif log_type == 'auth':
            timestamp, event_type, user_id, ip = groups
        else:
            return None

        return {
            'timestamp': timestamp,
            'ip_address': ip,
            'event_type': event_type,
            'user_id': user_id if 'user_id' in locals() else None,
            'raw_line': raw_line,
            'source_file': source_file,
            'log_format': 'plaintext'
        }

    def get_parsed_logs(self):
        return self.parsed_logs