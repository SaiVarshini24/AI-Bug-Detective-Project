# 🔍 AI Bug Detective

**A Python-based bug detection and traceback analysis tool built using Streamlit.**

AI Bug Detective is a project designed to help developers understand Python errors more easily. It provides an interface where users can upload Python files, paste error logs, and describe bugs to inspect the error details and execution path.

## 🚀 Features

- **Python File Upload:** Upload one or more `.py` files.
- **Error Log Analysis:** Paste Python traceback logs for analysis.
- **Bug Description:** Provide additional information about the issue.
- **Exception Detection:** Identify the exception type and error message.
- **Crash Location:** Display the file, line number, and function where the error occurred.
- **Call Path Visualization:** View the sequence of function calls associated with the error.
- **Missing File Detection:** Identify files referenced in the traceback that were not uploaded.
- **GitHub Repository Input:** Provide an optional GitHub repository URL.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pytest
- Requests

## 📁 Project Structure

```text
AI-Bug-Detective-Project/
│
├── bug_detective/
│   └── Traceback parsing modules
│
├── tests/
│   └── Project test files
│
├── app.py
│
├── requirements.txt
│
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/SaiVarshini24/AI-Bug-Detective-Project.git
```

**2. Open the project folder**

```bash
cd AI-Bug-Detective-Project
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run app.py
```

## 💻 How to Use

1. Start the application.
2. Upload your Python code files.
3. Paste the error traceback into the Error Log section.
4. Enter a short description of the bug (optional).
5. Add a GitHub repository URL if required (optional).
6. Click **Run Diagnosis**.
7. View the exception details, crash location, and call path.

## 🎯 Project Objective

The main objective of this project is to simplify Python debugging by presenting traceback information in an organized and user-friendly interface.

## 🔮 Future Enhancements

- AI-powered bug explanation.
- Automatic code correction suggestions.
- Test case generation.
- GitHub repository analysis.
- Sandbox-based code verification.

## 👩‍💻 Author

**Gottumukkala Sai Varshini**

GitHub: [SaiVarshini24](https://github.com/SaiVarshini24)

---

⭐ If you find this project interesting, feel free to explore the repository!
