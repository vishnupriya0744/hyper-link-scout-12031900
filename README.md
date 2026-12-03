# 📝 Hyper Link Scout
A lightweight command-line tool that scans Markdown files for broken links and reports status codes.

---
## ✨ Features
- 🔍 Automatically extracts all standard Markdown formatted links.
- ⚡ Validates URLs using asynchronous-style sequential HTTP HEAD requests.
- 📊 Generates a clean summary report of working versus broken links.
- 🛠️ Handles network timeouts and redirects gracefully to ensure accuracy.

---
## 🛠️ Technologies Used
- 🐍 Python 3
- 📦 Requests Library
- 🧬 Regular Expressions (re)

---
## 📁 Project Structure
- `link_scout.py`: The main logic for parsing markdown and performing network checks.
- `requirements.txt`: Project dependencies for easy installation.
- `README.md`: Documentation and usage instructions.

---
## 🚀 How to Run
1. Clone the repository to your local machine.
2. Install the required dependencies:
```bash
pip install requests
```
3. Run the script against any Markdown file:
```bash
python link_scout.py README.md
```

---
## 📸 Sample Output
![Preview](preview.svg)

---
## 🎓 What I Learned
- Implementing robust regex patterns to accurately capture URL structures in text.
- Using HTTP HEAD requests instead of GET to save bandwidth during validation.
- Managing CLI arguments and providing user feedback through terminal coloring.
- Error handling for diverse network scenarios like DNS failures and SSL errors.

---
## 🎯 About the Project
This project was built to automate the tedious process of manually verifying that all documentation links remain functional before a release. It provides a simple, dependency-light solution for developers who want to maintain high-quality project documentation.