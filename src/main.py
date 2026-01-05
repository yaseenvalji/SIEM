import os


def read_log_file(file_path):
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found")
        return []
    
    logs = []
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                logs.append(line)
    
    return logs


def main():
    print("LogSentinel - Log Analysis Tool")
    print("=" * 50)
    
    log_file = input("Enter log file path: ")
    logs = read_log_file(log_file)
    
    if logs:
        print(f"\nLoaded {len(logs)} log entries")
        print("\nFirst 5 entries:")
        for i, log in enumerate(logs[:5], 1):
            print(f"{i}. {log}")
    else:
        print("No logs loaded")


if __name__ == '__main__':
    main()
