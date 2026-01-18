
# WhatsApp Chat Analysis 📊

Analyze your WhatsApp chat history with this beautiful, easy-to-use web application built with Flask. Visualize conversation trends, user activity, emoji usage, and more.

## ✨ Features

- **Stats Overview**: Total messages, words, links, and media count.
- **Activity Maps**: Discover the busiest months and days of the week.
- **Timeline Analysis**: Track activity over months and specific days.
- **Word Cloud**: Visualize the most frequently used words.
- **Emoji Analysis**: See which emojis are used the most.
- **Most Active Users**: Identify who contributes the most to the conversation (Group Chats).
- **Sentiment Analysis**: (Integrated in foundational logic for future expansion).

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Data Processing**: Pandas, NumPy
- **Natural Language Processing**: NLTK, URLExtract
- **Visualization**: Matplotlib, Seaborn, WordCloud
- **Frontend**: HTML5, CSS3 (Custom Dark Theme)

## 🚀 Getting Started

### Prerequisites

- Python 3.7+ installed on your machine.

### Installation

1. **Clone the repository** (or download usage files):
   ```bash
   git clone <repository-url>
   cd Whatsapp_Chat_Analysis
   ```

2. **Create a Virtual Environment** (Recommended):
   ```bash
   # Windows
   python -m venv myenv
   .\myenv\Scripts\Activate.ps1

   # Mac/Linux
   python3 -m venv myenv
   source myenv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: If `requirements.txt` is missing, install manually: `pip install flask pandas matplotlib seaborn wordcloud nltk emoji urlextract`)*

### Running the App

1. Start the Flask server:
   ```bash
   python app.py
   ```
2. Open your web browser and go to:
   `http://127.0.0.1:5000`

### How to Use

1. **Export Chat**: Open a WhatsApp chat on your phone > Tap options (three dots) > More > Export Chat > **Without Media**.
2. **Upload**: Upload the generated `.txt` file on the web app homepage.
3. **Analyze**: Select a specific user or "Overall" to view detailed insights.

## 📂 Project Structure

```
Whatsapp_Chat_Analysis/
├── app.py              # Main Flask application
├── preprocessor.py     # Data cleaning and parsing logic
├── helper.py           # Statistical analysis and plotting functions
├── templates/
│   └── index.html      # Frontend HTML template
├── static/
│   └── css/
│       └── style.css   # Custom styling
└── README.md           # Project documentation
```

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
