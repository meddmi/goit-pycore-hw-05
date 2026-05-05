"""Task 3: Log File Analysis"""
import sys
import re
from typing import Iterator
from collections import Counter
from colorama import Fore

LINE_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>[A-Z]+)\s+"
    r"(?P<message>.+)$"
)

def read_lines(file_path: str) -> Iterator[str]:
    """Generator function to read lines from a file."""
    with open(file_path, 'r', encoding="utf-8") as file:
        for line in file:
            yield line.strip()

def load_logs(file_path: str) -> list[dict[str, str]]:
    """Load logs from a file and return a list of parsed log records."""
    try:
        parsed_lines = []
        for line in read_lines(file_path):
            record = parse_log_line(line)
            if record:
                parsed_lines.append(record)

        return parsed_lines
    except FileNotFoundError:
        print(f"{Fore.RED}File not found: {file_path}{Fore.RESET}")
    except OSError as e:
        print(f"{Fore.RED}I/O error: {e}{Fore.RESET}")

    return []

def parse_log_line(line: str) -> dict[str, str]:
    """Parse a single log line and return a dictionary with its components."""
    match = LINE_PATTERN.match(line)
    if not match:
        print(f"{Fore.RED}Malformed log line: {line}{Fore.RESET}")
        return {}

    return {
        "timestamp": match.group("timestamp"),
        "level": match.group("level"),
        "message": match.group("message"),
    }

def count_logs_by_level(logs: list[dict[str, str]]) -> dict[str, int]:
    """Count the number of log entries for each log level."""
    logs_by_level = Counter(level for log in logs if (level := log.get("level")))
    return dict(logs_by_level)

def display_log_counts(counts: dict[str, int]) -> None:
    """Display the count of log entries for each log level."""
    print(f"{Fore.BLUE}Log Level        |      Count{Fore.RESET}")
    print(f"{Fore.BLUE}-----------------|-----------{Fore.RESET}")

    for level, count in counts.items():
        print(f"{Fore.BLUE}{level:<17}|{count:^10}{Fore.RESET}")

def filter_logs_by_level(logs: list[dict[str, str]], level: str) -> list[dict[str, str]]:
    """Filter logs by a specific log level."""
    return [log for log in logs if log.get("level") == level]

def display_filtered_logs(logs: list[dict[str, str]], level: str) -> None:
    """Display logs grouped by their log level."""
    if not logs:
        print(f"\n{Fore.RED}No logs found for level '{level}'.{Fore.RESET}")
        return

    print(f"\n{Fore.GREEN}Logs details for level '{level}':{Fore.RESET}")
    for log in logs:
        print(f"{Fore.GREEN}{log['timestamp']} - {log['message']}{Fore.RESET}")

def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}No file path provided. Usage: python task03.py <file_path>{Fore.RESET}")
        return

    log_path = sys.argv[1]
    parsed_logs = load_logs(log_path)
    counts = count_logs_by_level(parsed_logs)
    display_log_counts(counts)

    if len(sys.argv) >= 3:
        level_to_filter = sys.argv[2].upper()
        filtered_logs = filter_logs_by_level(parsed_logs, level_to_filter)
        display_filtered_logs(filtered_logs, level_to_filter)

if __name__ == "__main__":
    main()
