# 🛡️ SpamGuard AI

### AI-Powered SMS & Corporate Email Spam Detection System

\<p align="center">   \<strong>Classical NLP • Machine Learning • Streamlit\</strong> \</p>

\<p align="center">   \<a href="[https://spamguard-ai-shafin.streamlit.app/](https://spamguard-ai-shafin.streamlit.app/)">     \<img src="[https://img.shields.io/badge/🚀\_Live_Demo-Open_App-brightgreen?style=for-the-badge](https://img.shields.io/badge/🚀_Live_Demo-Open_App-brightgreen?style=for-the-badge)" alt="Live Demo">   \</a>   \<img src="[https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" alt="Streamlit">   \<img src="[https://img.shields.io/badge/ML-Scikit--learn-orange?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/ML-Scikit--learn-orange?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" alt="Scikit-learn"> \</p>

**🌐 Live Application:** [https://spamguard-ai-shafin.streamlit.app/](https://spamguard-ai-shafin.streamlit.app/)

SpamGuard AI is an intelligent spam detection web application that uses Classical Natural Language Processing (NLP) and Machine Learning to classify SMS messages and corporate emails as **Spam or Ham (Legitimate)**.

The project investigates how different text preprocessing techniques, feature representations, and machine learning classifiers perform across two communication domains: short SMS messages and longer corporate emails.

It combines experimental research with an interactive web application, allowing users to test messages and explore model performance.

---

## 📌 Project Overview

SpamGuard AI was developed to explore the effectiveness of classical NLP techniques for spam classification across different types of communication.

The project uses two benchmark datasets:

- **SMS Spam Collection:** Short and informal mobile messages.
- **Enron-Spam:** Longer corporate email messages.

Multiple preprocessing variants, text representations, and classification algorithms were evaluated using a stratified train-validation-test strategy.

The best-performing configurations were selected based on validation performance and evaluated on the held-out test sets.

## ✨ Key Features

### 1. Overview Dashboard

- Total prediction statistics
- Spam and Ham distribution
- SMS and email prediction breakdown
- Spam rate visualization
- Recent prediction activity

### 2. SMS Spam Detection

- Enter or paste an SMS message
- Classify messages as Spam or Ham
- Display Spam probability
- Display Ham probability
- Show model confidence

### 3. Corporate Email Detection

- Enter email subject and body
- Analyze corporate email content
- Predict Spam or Ham
- Display prediction probabilities and confidence

### 4. Prediction History

- View previous predictions
- Search message history
- Filter by dataset
- Filter by prediction result
- Export prediction records as CSV

*Note: Prediction history is currently session-based and is not permanently stored in a database.*

### 5. Model Performance

- Test accuracy comparison
- Macro-F1 comparison
- Selected model information
- Feature representation details
- Classifier configuration

---

## 🧠 NLP & Machine Learning Methodology

The research follows a classical NLP workflow using techniques covered in Weeks 1–5.

### 1. Dataset Information

| Dataset             | Messages |   Ham |  Spam |
| ------------------- | -------: | ----: | ----: |
| SMS Spam Collection |    5,171 | 4,518 |   653 |
| Enron-Spam          |   10,000 | 5,200 | 4,800 |

The SMS dataset contains 5,171 unique messages after exact deduplication. The Enron-Spam dataset uses a 10,000-email sample.

### 2. Text Preprocessing

The experiments investigate multiple preprocessing variants, including:

- HTML tag and entity cleaning
- URL removal
- Email address removal
- Emoji and digit removal
- Lowercase conversion
- Alphabetic token extraction
- Stop-word removal
- Stemming

### 3. Text Representations

Four text representation approaches were evaluated:

| Representation          | Description                                         |
| ----------------------- | --------------------------------------------------- |
| Bag of Words (BoW)      | Represents text using word occurrence counts        |
| Unigram TF-IDF          | Represents words using TF-IDF weights               |
| Unigram + Bigram TF-IDF | Captures individual words and two-word combinations |
| Averaged Word2Vec       | Uses averaged word embeddings                       |

### 4. Classification Algorithms

The following classifiers were investigated:

- Majority Class Baseline
- Multinomial Naive Bayes
- Logistic Regression
- Multi-Layer Perceptron (MLP)

The MLP was used as an optional classifier for averaged Word2Vec representations.

### 5. Evaluation Strategy

The experiments use a stratified 70/15/15 split:

- 70% Training
- 15% Validation
- 15% Testing

Validation performance was used for model selection. Final reported metrics were calculated on the held-out test sets.

---

## 📊 Final Model Performance

The selected models achieved the following results on the test datasets:

| Evaluation Metric |    SMS |  Enron |
| ----------------- | -----: | -----: |
| Accuracy          | 98.07% | 98.33% |
| Macro-F1          | 95.44% | 98.33% |

### Selected Configurations

**SMS Spam Collection**

- Feature Representation: Bag of Words
- Classifier: Logistic Regression
- Regularization Parameter: C = 100

**Enron Corporate Email**

- Feature Representation: Unigram TF-IDF
- Classifier: Logistic Regression
- Regularization Parameter: C = 10

**Important:** These values represent offline test-set research results. They should not be interpreted as live website prediction accuracy or a guarantee that every message will be classified correctly.

---

## 🖥️ Application Screenshots

The following screenshots demonstrate the main application interfaces.

### 1. Overview Dashboard



### 2. SMS Spam Detection



### 3. Corporate Email Detection



### 4. Prediction History



### 5. Model Performance



---

## 🛠️ Technology Stack

| Category                    | Technologies       |
| --------------------------- | ------------------ |
| Programming Language        | Python             |
| Machine Learning            | Scikit-learn       |
| Natural Language Processing | NLTK               |
| Data Processing             | Pandas, NumPy      |
| Web Framework               | Streamlit          |
| Visualization               | Plotly             |
| Model Serialization         | Joblib             |
| Research Environment        | Google Colab       |
| Code Editor                 | Visual Studio Code |
| Version Control             | Git and GitHub     |

---

## 📁 Project Structure

```text
SpamGuard-AI/
│
├── app.py
│   └── Main Streamlit application
│
├── spam_models.joblib
│   └── Trained SMS and Enron model artifacts
│
├── requirements.txt
│   └── Python dependencies
│
├── README.md
│   └── Project documentation
│
├── .gitignore
│   └── Files excluded from Git tracking
│
└── screenshots/
    ├── overview.png
    ├── sms-detection.png
    ├── email-detection.png
    ├── prediction-history.png
    └── model-performance.png
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python installed on your computer
- Git installed
- GitHub account

### 1. Clone the Repository

```bash
git clone https://github.com/shafinsoft/SpamGuard-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd SpamGuard-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

### 5. Open in Browser

```text
http://localhost:8501
```

---

## 📚 Dataset Sources

- [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- [Enron-Spam Dataset — SetFit](https://huggingface.co/datasets/SetFit/enron_spam)

The datasets are used for academic experimentation and model evaluation.

---

## 🔬 Research Contributions

This project explores:

1. Classical NLP-based spam classification across SMS and corporate email.
2. Comparison of multiple preprocessing variants.
3. Evaluation of BoW, TF-IDF, bigram TF-IDF, and averaged Word2Vec representations.
4. Comparison of traditional machine learning classifiers.
5. Domain-specific model selection for SMS and corporate email.
6. Practical implementation of selected models in an interactive web application.

## ⚠️ Limitations

- The application uses trained models based on the selected benchmark datasets.
- Real-world messages may contain patterns not represented in the training data.
- Prediction probabilities are model estimates, not guarantees.
- Prediction history is currently session-based.
- The application is intended as a research and demonstration project, not a complete enterprise email security solution.

---

## 👨‍💻 Author

**MD SHAKIB HASAN SHAFIN**

Computer Science & Engineering Student

**Areas of Interest**

- Machine Learning
- Data Science
- Natural Language Processing
- Artificial Intelligence

**GitHub:** [shafinsoft](https://github.com/shafinsoft)

**Project Repository:** [SpamGuard AI](https://github.com/shafinsoft/SpamGuard-AI)

**Live Demo:** [Try SpamGuard AI](https://spamguard-ai-shafin.streamlit.app/)

---

\<p align="center">   \<strong>SpamGuard AI — Making Digital Communication Safer with Classical NLP.\</strong> \</p>

\<p align="center">   ⭐ If you find this project useful, consider giving the repository a star! \</p>
