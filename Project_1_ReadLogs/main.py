from analyzer.engine import LogAnalyzer


def main():
    analyzer = LogAnalyzer()

    while True:
        print("\n=== Smart Log Analyzer ===")
        print("1. Analyze log file")
        print("2. Show summary & details")
        print("3. Export report to file")
        print("4. Exit")

        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            path = input("Enter log file path (default: sample.log): ").strip()
            if not path:
                path = "sample.log"
            try:
                analyzer.parse_file(path)
            except FileNotFoundError:
                print(f"File not found: {path}")

        elif choice == "2":
            counts, entries = analyzer.get_summary()
            print("\n--- Summary ---")
            print(f"INFO:    {counts['INFO']}")
            print(f"WARNING: {counts['WARNING']}")
            print(f"ERROR:   {counts['ERROR']}")
            print("\n--- Errors & Warnings ---")
            for entry in entries:
                print(entry.format_line())

        elif choice == "3":
            analyzer.export_report("report.txt")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
