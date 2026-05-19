# 💱 Live Currency Converter PRO

A real-time desktop currency converter application built with **Python**, **PySide6 (Qt)**, and the **ExchangeRate-API**.

---

## 📸 Overview

This application provides a clean, user-friendly GUI for converting between currencies using live exchange rates fetched directly from an external API. It was built with Qt Designer for the interface and PySide6 for the backend logic.

---

## ✨ Features

- 🔴 **Live exchange rates** via ExchangeRate-API
- 🖥️ **Qt-based GUI** designed with Qt Designer (`.ui` file)
- ✅ **Input validation** — handles empty fields and non-numeric input gracefully
- ⚡ **Optimized** — skips API call when source and target currencies are the same
- 🌐 **Network error handling** — friendly message if internet connection is unavailable
- 💡 **Dynamic UI loading** — resolves `.ui` file path automatically regardless of working directory

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| PySide6 | GUI framework (Qt for Python) |
| Qt Designer | UI layout design (`.ui` file) |
| requests | HTTP requests to the exchange rate API |
| ExchangeRate-API | Live currency data provider |

---

## 📁 Project Structure

```
currency-converter/
│
├── main.py                  # Main application logic
├── currency_converter.ui    # Qt Designer UI file
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.8+ installed. Then install the required packages:

```bash
pip install PySide6 requests
```

### Running the Application

```bash
python main.py
```

---

## 🔑 API Configuration

This project uses [ExchangeRate-API](https://www.exchangerate-api.com/) for live currency data.

The API key is currently hardcoded in `main.py`. For production use, it is recommended to store it in an environment variable:

```python
import os
API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")
```

Then set the environment variable before running:

```bash
# Linux / macOS
export EXCHANGE_RATE_API_KEY="your_api_key_here"

# Windows (Command Prompt)
set EXCHANGE_RATE_API_KEY=your_api_key_here
```

You can get a free API key at [https://www.exchangerate-api.com](https://www.exchangerate-api.com).

---

## ⚙️ How It Works

1. User enters an amount and selects source/target currencies from the dropdowns.
2. On clicking **Convert**, the app validates the input.
3. If valid, it sends a `GET` request to the ExchangeRate-API endpoint.
4. The exchange rate is extracted from the JSON response.
5. The converted result is displayed on the UI label.

---

## 🛡️ Error Handling

| Scenario | Behavior |
|---|---|
| Empty amount field | Warning dialog prompts user to enter a value |
| Non-numeric input | Error dialog asks for a valid numeric value |
| Same source & target currency | Result displayed instantly, no API call made |
| API error / invalid key | Error message shown in the result label |
| No internet connection | Critical dialog informs the user to check their connection |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

---

## 📬 Contact

If you have any questions or suggestions, feel free to reach out via GitHub Issues.