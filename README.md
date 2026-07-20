# 📦 JSON Formatter & Validator

<div align="center">

# 📦 JSON Formatter & Validator

### A Professional Python CLI Utility for JSON Validation, Formatting & Analysis

A modern command-line application built with Python that helps developers validate JSON, format messy JSON into readable structures, minify JSON for production, inspect JSON files, and analyze JSON statistics—all from an interactive terminal interface.

Designed as a practical developer utility while demonstrating core Python concepts including file handling, recursion, JSON parsing, exception handling, user input validation, and CLI application design.

<br>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![CLI](https://img.shields.io/badge/CLI-Application-blue?style=for-the-badge)
![JSON](https://img.shields.io/badge/JSON-Formatter-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-brightgreen?style=for-the-badge)

**Fast • Lightweight • Beginner Friendly • Developer Utility**

</div>

---

# 📖 Overview

JSON (JavaScript Object Notation) has become the standard data format for APIs, configuration files, cloud services, databases, and modern web applications. Developers frequently encounter JSON that is poorly formatted, invalid, or difficult to read.

This project provides a simple yet powerful command-line utility that allows users to:

* Validate JSON syntax
* Format JSON with proper indentation
* Minify JSON for production use
* Load JSON directly from files
* Save formatted JSON
* Analyze JSON structure and complexity
* Display useful JSON statistics

The project is intentionally lightweight while demonstrating practical Python programming techniques that are commonly used in real-world software development.

---

# ✨ Features

## ✅ JSON Validation

Instantly validates JSON input and reports syntax errors with clear error messages.

Example:

```text
✅ Valid JSON!

or

❌ Invalid JSON!
Error: Expecting property name enclosed in double quotes...
```

---

## 📄 Pretty Formatter

Convert compressed or unreadable JSON into a beautifully formatted structure using proper indentation.

Before

```json
{"name":"Alice","age":21,"skills":["Python","Java"]}
```

After

```json
{
    "name": "Alice",
    "age": 21,
    "skills": [
        "Python",
        "Java"
    ]
}
```

---

## 📦 JSON Minifier

Remove unnecessary spaces, indentation, and line breaks to create compact JSON suitable for APIs and production environments.

Example

```json
{"name":"Alice","age":21,"skills":["Python","Java"]}
```

---

## 📂 Open JSON Files

Load and inspect JSON directly from files.

Supported workflow:

* Read JSON file
* Validate automatically
* Display formatted JSON
* Show JSON statistics

---

## 💾 Save Formatted JSON

After formatting, users can save the cleaned JSON into a new output file without modifying the original.

---

## 📊 JSON Statistics

Automatically analyzes JSON structures and displays:

* Total Objects
* Arrays
* Keys
* Maximum Nesting Depth
* File Size (for JSON files)

Example

```text
📊 JSON Statistics

Objects : 6
Arrays  : 3
Keys    : 19
Depth   : 5
File Size : 714 bytes
```

---

## 🎨 Colored Terminal Output

Uses **Colorama** to provide:

* 🟢 Success messages
* 🔴 Error messages
* 🟣 Statistics
* 🔵 Headers

making the CLI more readable and user-friendly.

---

## 🔁 Interactive Menu

Navigate through features without restarting the application.

```text
1. Validate JSON
2. Format JSON
3. Minify JSON
4. Open JSON File
5. Exit
```

---

# 🚀 Application Workflow

```text
                    Start
                      │
                      ▼
             Display Main Menu
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
 Validate        Format JSON      Minify JSON
      │               │                │
      │               ▼                ▼
      │         Parse JSON        Parse JSON
      │               │                │
      ▼               ▼                ▼
 Show Errors     Pretty Print     Compact Output
      │               │
      │               ▼
      │       Save Formatted File
      │
      └───────────────┐
                      ▼
             Open JSON File
                      │
                      ▼
             Read & Validate File
                      │
                      ▼
              Display Statistics
                      │
                      ▼
                    Exit
```

---

# 🏗 Project Architecture

```text
                    User
                      │
                      ▼
             Interactive CLI
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
 Validation      Formatter        Minifier
      │               │                │
      └───────────────┼────────────────┘
                      ▼
                 JSON Parser
                 (json.loads)
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
   File Reader   Statistics     File Writer
        │             │             │
        └─────────────┴─────────────┘
                      ▼
               Terminal Output
```

---

# 📂 Project Structure

```text
JSONFormatter/

├── main.py
├── sample.json
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

# 🧪 Example Session

```text
==================================================
📦 JSON Formatter & Validator
==================================================

1. Validate JSON
2. Format JSON
3. Minify JSON
4. Open JSON File
5. Exit

Choose an option: 2

Paste your JSON...

📄 Formatted JSON

{
    "name": "Alice",
    "age": 21,
    "skills": [
        "Python",
        "Java"
    ]
}

📊 JSON Statistics

Objects : 1
Arrays  : 1
Keys    : 3
Depth   : 2

Save formatted JSON? (y/n): y

✅ JSON saved successfully.
```

---

# ⚙️ Technologies Used

| Technology | Purpose                     |
| ---------- | --------------------------- |
| Python     | Core Programming Language   |
| json       | JSON Parsing & Formatting   |
| os         | File Size & File Operations |
| colorama   | Colored Terminal Output     |

---

# 🛠 Installation

## Clone the repository

```bash
git clone https://github.com/codedivaa/JSONFormatter.git
```

## Navigate into the project

```bash
cd JSONFormatter
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

---

# 🎯 Skills Demonstrated

* Python Programming
* JSON Parsing
* File Handling
* Exception Handling
* Recursive Algorithms
* Data Traversal
* CLI Development
* User Input Validation
* Error Handling
* Clean Code Organization
* Terminal UI Design

---

# 🌟 Why This Project?

This project was built to provide a practical developer utility while strengthening core Python programming skills.

It demonstrates how to build an interactive command-line application capable of processing structured data, validating user input, working with files, and producing meaningful insights from JSON documents.

The project balances simplicity with real-world usefulness, making it suitable for both learning and day-to-day development tasks.

---

# 🔮 Future Improvements

* JSON to YAML Converter
* YAML to JSON Converter
* XML to JSON Converter
* JSON Difference Checker
* JSON Search Utility
* JSON Schema Validation
* Clipboard Support
* Syntax Highlighting
* Batch File Processing
* Drag-and-Drop File Support
* GUI Version using CustomTkinter
* REST API Mode
* Export Statistics Report

---

# 🤝 Contributing

Contributions are welcome!

You can improve this project by adding new formatting options, enhancing the statistics engine, optimizing performance, or introducing support for additional data formats.

If you'd like to contribute:

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Open a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

See the **LICENSE** file for more details.

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

Made with ❤️ using Python.

</div>
