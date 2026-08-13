# Emotion Detection Web Application

An AI-powered web application that analyzes customer feedback text to detect expressed emotions (anger, disgust, fear, joy, sadness) and identify the dominant emotion using Watson NLP and Flask.

🌐 **Live Demo on Vercel:** [nlp-emotion-detection.vercel.app](https://nlp-emotion-detection-git-main-zaid-shaheen-777s-projects.vercel.app/)

---


## 🚀 Features

* **Natural Language Processing:** Connects to Watson NLP Emotion Detection service to predict emotional sentiments.
* **Dominant Emotion Extraction:** Evaluates individual emotion scores (`anger`, `disgust`, `fear`, `joy`, `sadness`) and extracts the primary detected emotion.
* **Flask Web Interface:** Provides an interactive Bootstrap user interface for submitting feedback and viewing formatted analysis.
* **Robust Error Handling:** Gracefully handles empty feedback, whitespace inputs, and API timeouts with helpful user notifications.
* **Unit Tested:** Includes comprehensive unit tests using `unittest` with mock API responses (100% pass rate).
* **High Code Quality:** Formatted and validated to achieve a **10.00/10** score on `pylint` static code analysis.

---

## 📁 Project Structure

```text
NLP-Emotion-Detection/
│
├── server.py                   # Main Flask web application server (Entry point)
├── test_emotion_detection.py   # Unit test suite (7 tests passing)
├── requirements.txt            # Python dependencies (flask, requests, pylint)
├── README.md                   # Project documentation
│
├── EmotionDetection/           # Core Python package
│   ├── __init__.py             # Exposes emotion_detector function
│   └── emotion_detection.py    # Watson NLP API integration & formatting
│
├── templates/
│   └── index.html              # Frontend user interface
│
└── static/
    └── mywebscript.js          # AJAX script for front-end requests
```

---

## 🛠️ Tech Stack & Requirements

* **Python 3.x**
* **Flask** (Web Framework)
* **Requests** (HTTP Library)
* **Pylint** (Static Code Analysis)
* **Unittest** (Testing Framework)

---

## ⚡ Quick Start & Local Execution

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Unit Tests
```bash
python -m unittest test_emotion_detection.py
```

### 3. Run Static Code Analysis (Pylint)
```bash
python -m pylint server.py
python -m pylint EmotionDetection/emotion_detection.py
```

### 4. Start the Web Server
```bash
python server.py
```

### 5. Access the Web Application
Open your browser and navigate to:
```text
http://localhost:5000
```

---

## 🧪 Sample Inputs & Output

### Input
> `I am so happy and excited about this wonderful gift!`

### Output
```text
For the given statement, the system response is 'anger': 0.01, 'disgust': 0.01, 'fear': 0.01, 'joy': 0.95 and 'sadness': 0.02. The dominant emotion is joy.
```

### Invalid Input / Blank Text
```text
Invalid text! Please try again!
```

---

## 📄 License

This project is licensed under the Apache License 2.0.
