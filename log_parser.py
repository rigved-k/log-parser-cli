import argparse

def extract_errors(file_path):
    try:
        with open(file_path, "r") as f:
            for line in f:
                if "ERROR" in line:
                    print(line.strip())
    except FileNotFoundError:
        print("❌ File not found!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Log Error Extractor")
    parser.add_argument("filepath", help="Path to log file")
    args = parser.parse_args()
    extract_errors(args.filepath)
