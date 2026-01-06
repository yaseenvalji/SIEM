from log_ingestion import LogIngestion


def main():
    print("LogSentinel - Log Analysis Tool")
    print("=" * 50)
    
    ingestion = LogIngestion()
    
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
    
    logs = ingestion.get_logs()
    
    if logs:
        print(f"\nTotal logs ingested: {len(logs)}")
        print("\nFirst 5 entries:")
        for i, log in enumerate(logs[:5], 1):
            if isinstance(log, dict) and 'raw_line' in log:
                print(f"{i}. {log['raw_line']}")
            else:
                print(f"{i}. {log}")
    else:
        print("No logs loaded")


if __name__ == '__main__':
    main()
