from log_ingestion import LogIngestion
from parser import LogParser
from detector import SuspiciousActivityDetector
from alerter import AlertGenerator

def main():
    print("LogSentinel - Log Analysis Tool")
    print("=" * 50)
    
    ingestion = LogIngestion()
    parser = LogParser()

    log_files = [
        'sample_logs/web_server.log',
        'sample_logs/system.log'
    ]
    
    for log_file in log_files:
        try:
            count = ingestion.ingest_from_file(log_file)
            print(f"Ingested {count} entries from {log_file}")
        except FileNotFoundError:
            print(f"Warning: {log_file} not found")
    
    raw_logs = ingestion.get_logs()
    parsed_logs = parser.parse_logs(raw_logs)
    detector = SuspiciousActivityDetector()
    anomalies = detector.detect_anomalies(parsed_logs)    
    alerter = AlertGenerator()
    alerter.print_summary(anomalies)
    
    if anomalies:
        report_path = alerter.generate_summary(anomalies)
        print(f"\nReport generated: {report_path}")
    print(f"Total anomalies detected: {len(anomalies)}")
    print(f"\nTotal logs ingested: {len(raw_logs)}")
    print(f"Total logs parsed: {len(parsed_logs)}")
    
    print("\nFirst 3 parsed entries:")
    for i, log in enumerate(parsed_logs[:3], 1):
        print(f"{i}. Timestamp: {log.get('timestamp')}, IP: {log.get('ip_address')}, Event: {log.get('event_type')}")

if __name__ == '__main__':
    main()
