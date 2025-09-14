# YouTube Channel Intelligence Scraper

A powerful, automated tool built with Python and Streamlit to extract comprehensive data and analytics from any YouTube channel's "About" page. Designed for marketers, researchers, and data analysts, this scraper efficiently gathers critical channel information and exports it into structured formats for immediate analysis.

![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.15.2-green)

## 🚀 Features

*   **Comprehensive Data Extraction:** Retrieves channel name, description, subscriber count, total videos, total views, join date, and country.
*   **Contact Discovery:** Automatically finds and extracts email addresses from the channel description.
*   **Social Media Mapping:** Identifies and parses links to Instagram, Twitter/X, Facebook, TikTok, and Linktree.
*   **All Link Aggregation:** Captures every single custom link listed on the channel's profile.
*   **Robust Web Driver Management:** Implements a 4-stage fallback system to automatically find, download, and configure ChromeDriver.
*   **User-Friendly Web Interface:** Built with Streamlit for an intuitive and interactive experience.
*   **Multiple Export Formats:** Download the scraped data as either an Excel (`.xlsx`) or CSV (`.csv`) file.
*   **Headless & Efficient:** Runs in the background without a graphical interface, ideal for server environments.

## 📊 Data Points Captured

| Category | Data Extracted |
| :--- | :--- |
| **Core Metrics** | Channel Name, Subscriber Count, Video Count, Total Views, Join Date, Country |
| **Description** | Full channel description text |
| **Contact Info** | Email address (from mailto links or parsed from description) |
| **Social Links** | Instagram, Twitter/X, Facebook, TikTok, Linktree |
| **Custom Links** | All other external links provided by the channel |

## 🛠️ Installation & Setup

### Prerequisites

1.  **Python 3.8 or higher** installed on your system.
2.  **Google Chrome** browser installed.

### Steps

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/youtube-channel-scraper.git
    cd youtube-channel-scraper
    ```

2.  **Create a Virtual Environment (Recommended)**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

    The `requirements.txt` includes:
    ```txt
    streamlit==1.28.1
    selenium==4.15.2
    beautifulsoup4==4.12.2
    pandas==2.1.3
    openpyxl==3.1.2
    requests==2.31.0
    webdriver-manager==4.0.1
    lxml==4.9.3
    ```

## 🚦 Usage

1.  **Run the Streamlit Application**
    ```bash
    streamlit run app.py
    ```
    *(Replace `app.py` with the actual name of your Python file)*

2.  **Open your browser** and navigate to the local URL shown in the terminal (typically `http://localhost:8501`).

3.  **Enter a valid YouTube channel URL** (e.g., `https://www.youtube.com/@MrBeast`) into the input field.

4.  **Select your desired output format** (Excel or CSV).

5.  Click the **"Start Scraping"** button.

6.  Once the scraping is complete, review the data displayed on the screen and click the **download button** to save the file.

## ⚙️ How It Works

The scraper uses a multi-layered approach:

1.  **Automated Browser:** The tool launches a headless Chrome browser using Selenium to simulate a real user visiting the YouTube channel's `/about` page.
2.  **Smart Parsing:** BeautifulSoup parses the HTML page source to extract the required information using sophisticated selectors and pattern matching.
3.  **Robust Driver Setup:** The script automatically attempts to set up ChromeDriver through four methods in sequence:
    *   Checks for a local `chromedriver.exe` file.
    *   Attempts to install the correct version using `webdriver-manager`.
    *   Falls back to the system's PATH.
    *   As a last resort, automatically downloads the correct version based on the detected Chrome browser.
4.  **Data Structuring:** All scraped data is cleaned, organized, and structured into a pandas DataFrame.
5.  **Export:** The DataFrame is seamlessly exported to the user's chosen format.


## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is developed for educational and research purposes. The developers are not responsible for how users utilize this tool. Users are responsible for ensuring their compliance with YouTube's Terms of Service and any applicable laws regarding web scraping and data collection.

---

**If you found this project helpful, please give it a ⭐ on GitHub!**
