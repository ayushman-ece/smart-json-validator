# 🧩 Smart JSON Validator & Formatter

## 📌 Project Overview
A Python command-line tool that validates JSON files, detects syntax errors, formats JSON data, and generates compact or readable output files.

## 🎯 Objectives
- Validate JSON syntax.
- Identify formatting errors.
- Format JSON into readable structures.
- Minify JSON files.
- Analyze basic JSON structure.

## ✨ Features
- JSON syntax validation
- Error line and column reporting
- Pretty JSON formatting
- JSON minification
- Object and array analysis
- Key extraction
- Custom output filename

## ⚙️ Workflow
1. Provide a JSON file.
2. Load and parse the JSON data.
3. Validate its syntax.
4. Analyze the data structure.
5. Format or minify the JSON.
6. Save the output file.

## 🛠️ Technologies Used
- Python
- json
- argparse
- pathlib

## 📂 Project Structure

```text
smart-json-validator/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-json-validator.git
cd smart-json-validator
```

No external packages required.

## ▶️ Usage

Validate and format:

```bash
python main.py sample.json
```

Minify:

```bash
python main.py sample.json --minify
```

Choose output filename:

```bash
python main.py sample.json -o output.json
```

## 🧠 Key Concepts Learned
- JSON parsing
- Serialization
- File handling
- Exception handling
- Dictionaries and lists
- Command-line arguments
- Data formatting

## ⚠️ Limitations
- Performs basic syntax validation.
- Does not validate custom JSON schemas.
- Does not detect application-specific data errors.

## 🔮 Future Improvements
- Add JSON Schema validation.
- Add recursive data analysis.
- Compare two JSON files.
- Add duplicate-key detection.
- Create a graphical interface.

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)