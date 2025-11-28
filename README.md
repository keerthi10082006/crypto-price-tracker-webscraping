🚀 Cryptocurrency Price Tracker – Web Scraping Project

A Python-based web scraping project that extracts real-time cryptocurrency prices from popular market websites and exports the data into CSV and Excel formats.
This project demonstrates automated data extraction, cleaning, and structured storage for analysis.

📌 Features

✔ Scrapes live cryptocurrency price data
✔ Extracts coin name, price, market cap, and daily changes
✔ Stores the data in CSV and Excel (.xlsx) formats
✔ Clean and structured DataFrame output
✔ Fully automated using Python scripts
✔ Easy to extend for more coins or websites

🛠 Technologies Used

Python 3
Requests
BeautifulSoup (bs4)
Pandas
OpenPyXL (for Excel export)


📂 Project Structure

Cryptocurrency-Price-Tracker/
│
├── scraper.py        # Main script for web scraping
├── requirements.txt  # List of dependencies
├── data.csv          # Output CSV file
├── data.xlsx         # Output Excel file
└── README.md         # Project documentation


▶ How to Run the Project

1. Clone the Repository

git clone https://github.com/your-username/Cryptocurrency-Price-Tracker.git
cd Cryptocurrency-Price-Tracker

2. Install Dependencies

pip install -r requirements.txt

3. Run the Script

python scraper.py
The extracted data will be saved as:
data.csv
data.xlsx


📊 Output Example

Cryptocurrency	Price (USD)	Market Cap	24h Change

Bitcoin	$68,500	$1.2T	+1.2%
Ethereum	$3,400	$410B	+0.8%


🌐 Sources

The data is scraped from publicly available cryptocurrency market pages such as:
CoinMarketCap

🧩 Future Enhancements

Add a GUI dashboard using Tkinter / Streamlit
Schedule scraping using Cron / Task Scheduler
Add database storage (SQLite / MongoDB)
Real-time notifications on price alerts

🤝 Contributing

Contributions are welcome!
Feel free to fork the repository and submit a pull request.

📧 Contact

For questions or collaboration:
keerthi10082006@gmail.com
