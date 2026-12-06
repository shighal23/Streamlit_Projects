# Streamlit Projects

Python aur Streamlit se banaye gaye interactive web applications ka collection. Is repository me beginner-friendly mini projects hain jo daily productivity, data visualization, machine learning aur simple automation jaise use cases cover karte hain.

## Project Overview

| Project | File | Overview |
|---|---|---|
| Weather App | [`weather_app.py`](./weather_app.py) | City ka naam dekar OpenWeather API se current temperature, humidity aur weather description dikhata hai. |
| Todo App | [`Todo_app.py`](./Todo_app.py) | Task add, delete aur file me store karne wala simple task manager hai. |
| Expense Tracker | [`expense_tracker_app.py`](./expense_tracker_app.py) | Daily expenses add aur CSV me save karta hai, category-wise aur monthly expense charts bhi banata hai. |
| Stock Price Prediction | [`stock_price_app.py`](./stock_price_app.py) | AAPL, GOOG, MSFT, TSLA aur AMZN ka historical closing data fetch karke chart aur Linear Regression se next-day price prediction dikhata hai. |
| Resume Analyzer | [`resume_analyzer.py`](./resume_analyzer.py) | PDF resume se text extract karke skills identify karta hai aur available job roles ke saath best match batata hai. |
| Chatbot | [`chatbot_app.py`](./chatbot_app.py) | Greetings, time aur Python jaise predefined queries ke answers dene wala rule-based chatbot hai. |
| Quiz App | [`quiz_app.py`](./quiz_app.py) | Multiple-choice questions ke saath timed quiz aur final score display karta hai. |
| Movie Recommender | [`movie_recommender.py`](./movie_recommender.py) | Movie content aur cosine similarity use karke related movie recommendations deta hai. |
| Password Strength Checker | [`password_checker.py`](./password_checker.py) | Password ki length, uppercase, lowercase, numbers aur special characters check karke strength aur improvement suggestions deta hai. |
| Fake News Detection | [`fake_news_app.py`](./fake_news_app.py) | TF-IDF aur Logistic Regression ke through news text ko real ya fake classify karta hai. |
| Student Result Management | [`student_result_app.py`](./student_result_app.py) | Student ke marks enter, average aur grade calculate aur results manage karta hai. |
| Simple Calculator | [`calculator_app.py`](./calculator_app.py) | Two numbers ke basic arithmetic operations provide karta hai. |

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- yFinance
- OpenWeather API
- PyPDF2
- NLTK
- Requests

## Getting Started

### 1. Repository Clone Karein

```bash
git clone https://github.com/shighal23/Streamlit_Projects.git
cd Streamlit_Projects
```

### 2. Virtual Environment Banayein

```bash
python -m venv .venv
```

Windows par activate karein:

```bash
.venv\Scripts\activate
```

### 3. Dependencies Install Karein

```bash
pip install streamlit pandas numpy matplotlib scikit-learn yfinance requests PyPDF2 nltk
```

### 4. App Run Karein

Kisi bhi app ko uske filename ke saath run karein. Example:

```bash
streamlit run stock_price_app.py
```

Ya expense tracker run karein:

```bash
streamlit run expense_tracker_app.py
```

App default browser me usually `http://localhost:8501` par open ho jayegi.

## Repository Structure

```text
Streamlit_Projects/
├── calculator_app.py
├── chatbot_app.py
├── expense_tracker_app.py
├── fake_news_app.py
├── movie_recommender.py
├── password_checker.py
├── quiz_app.py
├── resume_analyzer.py
├── stock_price_app.py
├── student_result_app.py
├── Todo_app.py
├── weather_app.py
└── README.md
```

## Notes

- Kuch apps external APIs ya internet connection par depend karti hain.
- Stock price app ke data predictions informational purpose ke liye hain; financial advice nahi hain.
- Weather app ko API key configuration ki zarurat ho sakti hai.
- Resume analyzer NLTK datasets ko first run par download kar sakta hai.

## Author

Created by **shighal23**

