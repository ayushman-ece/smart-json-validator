
import json
import argparse
from pathlib import Path


def load_json(file_path):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError("JSON file not found.")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def analyze_json(data):
    if isinstance(data, dict):
        return {
            "type": "Object",
            "items": len(data),
            "keys": list(data.keys())
        }

    if isinstance(data, list):
        return {
            "type": "Array",
            "items": len(data),
            "keys": []
        }

    return {
        "type": type(data).__name__,
        "items": 1,
        "keys": []
    }


def save_json(data, output_file, minify=False):
    with open(output_file, "w", encoding="utf-8") as file:
        if minify:
            json.dump(data, file, separators=(",", ":"))
        else:
            json.dump(data, file, indent=4, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Validate and format JSON files."
    )

    parser.add_argument("input", help="Input JSON file")

    parser.add_argument(
        "-o", "--output",
        default="formatted.json",
        help="Output filename"
    )

    parser.add_argument(
        "--minify",
        action="store_true",
        help="Remove unnecessary JSON whitespace"
    )

    args = parser.parse_args()

    try:
        data = load_json(args.input)
        stats = analyze_json(data)

        print("\nJSON is VALID!")
        print(f"Data type: {stats['type']}")
        print(f"Items: {stats['items']}")

        if stats["keys"]:
            print(f"Keys: {', '.join(stats['keys'])}")

        save_json(data, args.output, args.minify)

        print(f"\nOutput saved to: {args.output}")

    except json.JSONDecodeError as error:
        print("Invalid JSON!")
        print(f"Line: {error.lineno}")
        print(f"Column: {error.colno}")
        print(f"Reason: {error.msg}")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
