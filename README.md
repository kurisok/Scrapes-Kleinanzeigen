# 📱 Kleinanzeigen iPhone Deal Parser (with AI & Telegram Bot)

A free, ready-to-use Python scraper that monitors **Kleinanzeigen** (formerly eBay Kleinanzeigen) for profitable iPhone listings and sends the best, most relevant deals straight to your **Telegram** chat via a bot.

It runs automatically in the background and uses a local vision-language model (**Qwen 2.5-VL 7B** via **Ollama**) to analyze listing descriptions and photos—filtering out cracked screens, broken back glass, and iCloud/SIM-locked devices before notifying you.

---

## ✨ Features

- **Automated Monitoring:** Continuously scrapes listings every 30 minutes (easily adjustable in `main.py` if you prefer an hourly schedule).
- **Smart Market Pricing:** Stores listings in a local SQLite database (`ebay.db`) to calculate the average price by **model, storage, and battery condition**.
- **AI-Powered Verification:** Uses `qwen2.5vl:7b` locally through Ollama to inspect both the listing text and images for hidden defects (cracks, iCloud lock, carrier lock) while ignoring harmless flaws like cracked screen protectors (*Panzerglas*).
- **Instant Telegram Alerts:** Sends formatted notifications with the model, storage, battery health, price, average market price, estimated profit, and a direct link to the listing.
- **Easy Configuration:** Customize target models, minimum profit threshold, Telegram credentials, and AI settings in one file (`config.py`).

---

## 🛠️ Prerequisites

- **Python 3.10+**
- **[Ollama](https://ollama.com/)** installed and running locally
- The **Qwen 2.5-VL 7B** model pulled in Ollama:
  ```bash
  ollama pull qwen2.5vl:7b
  ```
- A **Telegram Bot Token** (from [@BotFather](https://t.me/BotFather)) and your **Telegram User ID** (e.g., from [@userinfobot](https://t.me/userinfobot))

---

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Make sure Ollama is running** with the `qwen2.5vl:7b` model available.

4. **Configure the bot** in `config.py` (see the Configuration section below).

5. **Run the parser:**
   ```bash
   python main.py
   ```

---

## ⚙️ Configuration (`config.py`)

Open `config.py` to adjust the script to your needs:

| Variable | Description | Example |
| :--- | :--- | :--- |
| `models_` | List of iPhone models to scrape (formatted as in Kleinanzeigen URLs) | `["iphone-13", "iphone-14", "iphone-15", "iphone-16"]` |
| `profit` | Minimum profit margin (in €) below the average price to trigger an alert | `50` |
| `token` | Your Telegram Bot API token | `"123456:ABC-DEF..."` |
| `telgram_ids` | List of Telegram chat/user IDs to receive deal alerts | `["123456789"]` |
| `MODEL` | Ollama model name used for image & text analysis | `"qwen2.5vl:7b"` |
| `seit_url` | Kleinanzeigen search filter query (region, battery, condition) | *(default set for Hamburg area)* |
| `skip_on` | If `True`, stops scanning a page after 15 already-seen listings | `False` |

---

## 📂 Project Structure

- `main.py` — Main loop that orchestrates scraping, filtering, DB storage, AI checks, and notifications.
- `parser.py` — Handles HTTP requests and HTML parsing for Kleinanzeigen listings and images.
- `ai.py` — Connects to Ollama (`qwen2.5vl:7b`) to validate listing photos and descriptions.
- `sqlit.py` — Manages the local SQLite database (`ebay.db`) and calculates average prices.
- `telegram.py` — Sends deal alerts to configured Telegram users.
- `config.py` — All user settings, AI prompt, and logging configuration.
- `requirements.txt` — Python package dependencies.

---

## 📜 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it.
