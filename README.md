# SpamGuard AI 🛡️
### Intelligent SMS Spam Detection using Machine Learning

SpamGuard AI is a machine-learning-powered application that detects whether an SMS message is **Spam** or **Ham (Legitimate)**. It uses Natural Language Processing (NLP), TF-IDF vectorization, and a trained machine learning classifier to analyze messages and generate predictions.

The project combines a **FastAPI backend** with a **Streamlit frontend**, providing an interactive interface for real-time and batch SMS spam detection.

## 🚀 Features

- **SMS Spam Detection:** Classifies messages as Spam or Ham.
- **Machine Learning:** Uses TF-IDF for text feature extraction and a trained classification model.
- **Prediction Confidence:** Displays confidence scores for predictions.
- **Interactive Dashboard:** Streamlit-based graphical interface.
- **REST API:** FastAPI backend for prediction requests.
- **Batch Prediction:** Analyze multiple SMS messages through the API and frontend.
- **Model Evaluation:** Includes model performance metrics.
- **Docker Support:** Docker configuration for containerized execution.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine learning |
| TF-IDF | Text vectorization |
| Pandas | Data processing |
| FastAPI | Backend API |
| Streamlit | Frontend dashboard |
| Joblib | Model serialization |
| Docker | Containerization |

## 📂 Project Structure

```text
spamguard-ai/
│
├── data/
│   └── SMSSpamCollection
│
├── models/
│   ├── spam_classifier.joblib
│   ├── metrics.json
│   └── .gitkeep
│
├── src/
│   ├── __init__.py
│   ├── download_data.py
│   ├── main.py
│   └── train.py
│
├── tests/
│   └── test_api.py
│
├── app.py
├── run.py
├── Dockerfile
├── Dockerfile.streamlit
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/itsokaaryan/spamguard-ai.git
```

### 2. Navigate to the project directory

```bash
cd spamguard-ai
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

Start both the FastAPI backend and Streamlit frontend using:

```bash
python run.py
```

The application will start the following services:

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

Keep the terminal running while using the application.

## 🔌 API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API and model status |
| POST | `/predict` | Predict a single SMS message |
| POST | `/predict/batch` | Predict multiple SMS messages |

### Example: Single Message Prediction

**Request**

```json
{
  "text": "Congratulations! You have won a free prize. Claim now!"
}
```

**Example response**

```json
{
  "label": "spam",
  "is_spam": true,
  "confidence": 0.98
}
```

*Note: This is an illustrative response. Actual predictions and confidence scores depend on the trained model.*

## 🧠 How It Works

1. **Input:** The user enters an SMS message.
2. **Preprocessing:** The text is prepared for machine learning.
3. **TF-IDF Vectorization:** Text is converted into numerical features.
4. **Classification:** The trained machine learning model analyzes the features.
5. **Prediction:** The application returns Spam or Ham with a confidence score.
6. **Display:** The Streamlit dashboard presents the result.

## 📊 Dataset

The project uses the SMS Spam Collection dataset, containing SMS messages labeled as:

- **Ham:** Legitimate messages.
- **Spam:** Unwanted or fraudulent messages.

The dataset is used to train and evaluate the classification model.

## 🐳 Docker Support

The repository includes Docker configuration files for containerized deployment.

Docker Compose configuration:

```bash
docker compose up --build
```

Refer to `docker-compose.yml` for the configured services and port mappings.

## 🔮 Future Improvements

- Improve model performance through experimentation with different algorithms.
- Add prediction history with database integration.
- Add user authentication.
- Improve dashboard analytics and visualizations.
- Deploy the application to a cloud platform.
- Add more advanced NLP techniques.

## 👨‍💻 Maintainer

**Aaryan Singh**

GitHub: [@itsokaaryan](https://github.com/itsokaaryan)

Repository: [SpamGuard AI](https://github.com/itsokaaryan/spamguard-ai)

## 🙌 Acknowledgements

This project was initially based on the work of [Anshu Sharma](https://github.com/anshusharma2033/tfidf-spam-classifier) and has been adapted and extended with changes to the application interface, execution workflow, and project documentation.

---

⭐ If you find this project interesting, consider giving the repository a star!