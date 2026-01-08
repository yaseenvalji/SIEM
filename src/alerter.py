import os
from datetime import datetime


class AlertGenerator:
    def __init__(self, output_dir='logs'):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def generate_summary(self, anomalies):
        if not anomalies:
            return None

        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = f'anomaly_summary_{timestamp}.txt'
        filepath = os.path.join(self.output_dir, filename)

        with open(filepath, 'w') as f:
            f.write(f'Anomaly Summary Report\n')
            f.write(f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
            f.write(f'{"=" * 80}\n\n')

            anomaly_counts = {}
            for anomaly in anomalies:
                anomaly_type = anomaly['type']
                anomaly_counts[anomaly_type] = anomaly_counts.get(anomaly_type, 0) + 1

            f.write(f'Summary:\n')
            for anomaly_type, count in anomaly_counts.items():
                f.write(f'  - {anomaly_type}: {count}\n')

            f.write(f'\n{"=" * 80}\n')
            f.write(f'Detailed Anomalies:\n')
            f.write(f'{"=" * 80}\n\n')

            for idx, anomaly in enumerate(anomalies, 1):
                f.write(f'{idx}. {anomaly["type"]}\n')
                f.write(f'   Reason: {anomaly.get("reason", "N/A")}\n')

                log = anomaly['log']
                f.write(f'   Source File: {log.get("source_file", "N/A")}\n')
                f.write(f'   Timestamp: {log.get("timestamp", "N/A")}\n')
                f.write(f'   Event Type: {log.get("event_type", "N/A")}\n')
                f.write(f'   IP Address: {log.get("ip_address", "N/A")}\n')
                f.write(f'   User ID: {log.get("user_id", "N/A")}\n')
                f.write(f'   Raw Log: {log.get("raw_line", "N/A")}\n')
                f.write(f'\n')

        return filepath

    def print_summary(self, anomalies):
        if not anomalies:
            print("No anomalies detected.")
            return

        print("\n" + "=" * 80)
        print("ANOMALY DETECTION SUMMARY")
        print("=" * 80 + "\n")

        anomaly_counts = {}
        for anomaly in anomalies:
            anomaly_type = anomaly['type']
            anomaly_counts[anomaly_type] = anomaly_counts.get(anomaly_type, 0) + 1

        print("Summary:")
        for anomaly_type, count in anomaly_counts.items():
            print(f"  - {anomaly_type}: {count}")

        print("\n" + "=" * 80 + "\n")

        for idx, anomaly in enumerate(anomalies, 1):
            print(f"{idx}. {anomaly['type']}")
            print(f"   Reason: {anomaly.get('reason', 'N/A')}")

            log = anomaly['log']
            print(f"   Source File: {log.get('source_file', 'N/A')}")
            print(f"   Timestamp: {log.get('timestamp', 'N/A')}")
            print(f"   Event Type: {log.get('event_type', 'N/A')}")
            print(f"   IP Address: {log.get('ip_address', 'N/A')}")
            print(f"   User ID: {log.get('user_id', 'N/A')}\n")