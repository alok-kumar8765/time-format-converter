
# ⏰ Time Format Converter

<p align="center">
  <b>A simple and user-friendly Time Format Converter built using Python and Tkinter.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/GUI-Tkinter-orange" />
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-brightgreen" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

<p align="center">
  <a href="https://github.com/alok-kumar8765">
    GitHub Profile
  </a>
</p>

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Purpose of the Project](#-purpose-of-the-project)
- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Setup and Execution](#-setup-and-execution)
- [How to Use](#-how-to-use)
- [Project Structure](#-project-structure)
- [DFD Diagram](#-data-flow-diagram-dfd)
- [ER Diagram](#-entity-relationship-er-diagram)
- [Working Principle](#-working-principle)
- [Advantages](#-advantages)
- [Disadvantages](#-disadvantages)
- [Limitations](#-limitations)
- [Bugs and Vulnerabilities](#-bugs-and-vulnerabilities)
- [Future Updates](#-future-updates)
- [Contributing](#-contributing)
- [Support and Star](#-support-and-star)
- [Author](#-author)
- [License](#-license)

---

## 📖 About the Project

The **Time Format Converter** is a desktop-based application developed using Python and the Tkinter GUI library.

This application allows users to convert time between two commonly used formats:

1. 12-Hour Format to 24-Hour Format.
2. 24-Hour Format to 12-Hour Format.

The application provides a simple graphical interface where users can enter a time, select the conversion option, and instantly view the converted result.

It also includes basic input validation and error messages to help users enter time correctly.

---

## 🎯 Purpose of the Project

The main purpose of this project is to make time conversion easy, fast, and convenient.

This project was developed to:

- Understand Python programming concepts.
- Learn GUI development using Tkinter.
- Practice conditional statements and exception handling.
- Understand time format conversion logic.
- Build a simple desktop application.
- Improve knowledge of user input validation.

---

## ✨ Features

- 🔄 Converts 12-hour time into 24-hour time.
- 🔄 Converts 24-hour time into 12-hour time.
- 🖥️ Simple graphical user interface.
- ⚡ Instant conversion results.
- ✅ Basic time validation.
- ⚠️ Error messages for invalid input.
- 🕒 Supports AM and PM formats.
- 🎨 Clean and beginner-friendly interface.
- 💻 Lightweight desktop application.
- 📦 No external Python packages required.

---

## 🛠️ Requirements

Before running this project, make sure you have:

| Requirement | Description |
|---|---|
| Python | Python 3.x |
| Tkinter | Python GUI library |
| Operating System | Windows, Linux or macOS |
| Code Editor | VS Code, PyCharm or any editor |
| RAM | Basic system memory |

**Python Libraries Used:**

- `tkinter` – To create the graphical user interface.
- `messagebox` – To display error messages.

Note: Tkinter is generally included with standard Python installations. Some Linux distributions require installing it separately.

---

## 📥 Installation

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/alok-kumar8765/time-format-converter.git
```

### Step 3: Navigate to Project Directory

```bash
cd time-format-converter
```

### Step 4: Check Tkinter

Run:

```bash
python -m tkinter
```

If the Tkinter test window opens, Tkinter is available.

---

## ⚙️ Setup and Execution

1. Download or clone this repository.
2. Open the project folder in your preferred code editor.
3. Locate the Python source file.
4. Run the following command:

```bash
python main.py
```

5. The Time Format Converter window will appear.

**Note:** If your Python file has a different name, replace `main.py` with your actual filename.

---

## 🚀 How to Use

### Convert 12-Hour to 24-Hour Format

Example input:

```text
02:30 PM
```

Click:

`12 Hour → 24 Hour`

Output:

```text
24-Hour Format: 14:30
```

### Convert 24-Hour to 12-Hour Format

Example input:

```text
14:30
```

Click:

`24 Hour → 12 Hour`

Output:

```text
12-Hour Format: 02:30 PM
```

### Additional Examples

| Input | Conversion | Output |
|---|---|---|
| 12:00 AM | 12 to 24 | 00:00 |
| 12:00 PM | 12 to 24 | 12:00 |
| 03:45 PM | 12 to 24 | 15:45 |
| 00:30 | 24 to 12 | 12:30 AM |
| 13:15 | 24 to 12 | 01:15 PM |
| 23:59 | 24 to 12 | 11:59 PM |

---

## 📂 Project Structure

```text
Time-Format-Converter/
│
├── main.py
│   └── Main Python application
│
├── README.md
│   └── Project documentation
│
└── LICENSE
    └── Project license (optional)
```

---

## 📊 Data Flow Diagram (DFD)

### Level 0 – Context Diagram

```mermaid
flowchart TD
    U[User] -->|Enter Time and Select Conversion| A[Time Format Converter]
    A -->|Converted Time or Error Message| U
```

### Level 1 – Detailed DFD

```mermaid
flowchart TD
    A[User] --> B[Enter Time]
    B --> C{Select Conversion}
    C -->|12 Hour to 24 Hour| D[12 to 24 Conversion]
    C -->|24 Hour to 12 Hour| E[24 to 12 Conversion]
    D --> F[Validate Input]
    E --> F
    F --> G{Valid Input?}
    G -->|Yes| H[Perform Conversion]
    G -->|No| I[Display Error Message]
    H --> J[Display Converted Time]
```

---

## 🗃️ Entity Relationship (ER) Diagram

This application does not use a database. Therefore, it does not have actual database entities or relationships.

The following conceptual diagram represents the application's main logical components.

```mermaid
flowchart TD
    U[User]
    I[Time Input]
    C[Conversion Operation]
    V[Input Validation]
    R[Conversion Result]
    E[Error Message]

    U --> I
    I --> C
    C --> V
    V -->|Valid| R
    V -->|Invalid| E
    R --> U
    E --> U
```

---

## ⚙️ Working Principle

The application uses simple mathematical and conditional logic.

### 12-Hour to 24-Hour Conversion

- If the period is PM and the hour is not 12, add 12.
- If the period is AM and the hour is 12, convert it to 00.
- Otherwise, retain the hour.

### 24-Hour to 12-Hour Conversion

- If the hour is greater than or equal to 12, use PM.
- If the hour is greater than 12, subtract 12.
- If the hour is 00, convert it to 12 AM.
- Otherwise, use AM.

---

## 👍 Advantages

- Easy to understand and operate.
- Fast time conversion.
- Beginner-friendly Python project.
- No database required.
- No third-party dependencies.
- Lightweight application.
- Useful for learning GUI development.

---

## 👎 Disadvantages

- Supports only basic time conversion.
- No date or timezone conversion.
- No conversion history.
- Limited user interface customization.
- No automated test suite included.

---

## ⚠️ Limitations

- Accepts only the specified time input formats.
- Does not support seconds.
- Does not support timezone conversion.
- Does not store previous conversions.
- Requires a graphical desktop environment.
- Does not provide batch time conversion.

---

## 🔒 Bugs and Vulnerabilities

The current project is a simple offline desktop application and does not require network access or user accounts.

However, some improvements are possible:

1. **Input Validation:** The current code uses basic validation. Strict format validation would improve reliability.
2. **Broad Exception Handling:** The use of a bare `except` can hide unexpected programming errors. Specific exceptions should be handled instead.
3. **Input Format:** Malformed inputs may produce error messages instead of helpful guidance.
4. **GUI Feedback:** The application could provide clearer instructions for incorrect input.
5. **Testing:** Automated tests should be added for midnight, noon, and invalid inputs.

No known critical security vulnerability has been identified from the supplied source code. This is not a formal security audit.

---

## 🔮 Future Updates

Possible improvements for upcoming versions:

- [ ] Add seconds support.
- [ ] Add date and time conversion.
- [ ] Add timezone conversion.
- [ ] Add conversion history.
- [ ] Add copy-to-clipboard functionality.
- [ ] Add dark mode.
- [ ] Improve GUI design.
- [ ] Add keyboard shortcuts.
- [ ] Add automated unit testing.
- [ ] Create an executable application (.exe).
- [ ] Add batch time conversion.

---

## 🤝 Contributing

Contributions are welcome!

If you want to improve this project:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Test your code.
5. Commit your changes.
6. Push your branch.
7. Submit a Pull Request.

Example:

```bash
git checkout -b feature/new-feature

git add .

git commit -m "Add new feature"

git push origin feature/new-feature
```

---

## ⭐ Support and Star

If you find this project useful:

- ⭐ Give this repository a star.
- 🍴 Fork the repository.
- 📢 Share it with your friends.
- 💡 Suggest new features.
- 🐛 Report bugs and issues.

Your support motivates me to create more Python projects!

---

## 👨‍💻 Author

**Alok Kumar**

GitHub: [@alok-kumar8765](https://github.com/alok-kumar8765)

---

## 📜 License

This project is intended for educational and learning purposes.

If you want to distribute it as open-source software, you can add an MIT License by creating a `LICENSE` file in the repository.

---

<p align="center">
  Made with ❤️ using Python and Tkinter
</p>

<p align="center">
  ⭐ Thanks for visiting my project! ⭐
</p>
