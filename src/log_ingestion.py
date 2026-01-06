import json
import os
from pathlib import Path


class LogIngestion:
    def __init__(self):
        self.logs = []

    def ingest_from_file(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Log file not found: {file_path}")

        file_extension = Path(file_path).suffix.lower()

        if file_extension == '.json':
            return self._ingest_json(file_path)
        elif file_extension in ['.log', '.txt']:
            return self._ingest_plaintext(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")

    def _ingest_json(self, file_path):
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)

            if isinstance(data, list):
                self.logs.extend(data)
            elif isinstance(data, dict):
                self.logs.append(data)
            else:
                raise ValueError("JSON must be a list of objects or a single object")

            return len(data) if isinstance(data, list) else 1

        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {file_path}: {str(e)}")

    def _ingest_plaintext(self, file_path):
        count = 0
        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    self.logs.append({'raw_line': line, 'source_file': file_path})
                    count += 1

        return count

    def get_logs(self):
        return self.logs

    def clear_logs(self):
        self.logs = []