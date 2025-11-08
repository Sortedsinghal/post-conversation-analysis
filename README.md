# 🧠 KIPPS.AI - Post Conversation Analysis System

A Django REST Framework application that performs automated post-conversation analysis for AI-user chats. It evaluates multiple qualitative parameters, computes scores, and generates overall satisfaction ratings with automated daily analysis.

## 📋 Overview

- Upload chat conversations in JSON format
- Analyze conversations across 10+ quality parameters
- Generate clarity, empathy, accuracy, and other scores
- Compute weighted overall satisfaction score
- Automate daily analysis using cron jobs
- Retrieve and review reports via REST API
- Simple architecture with no machine learning required

## ✨ Features

- 💬 **Conversation Upload**: JSON-based chat conversation uploads
- 📊 **Multi-Parameter Analysis**: 10+ comprehensive analysis metrics
- 🧠 **Performance Scoring**: Weighted overall performance calculation
- 🕒 **Automated Analysis**: Daily cron job automation with django-crontab
- 💾 **Data Persistence**: Store and retrieve results via REST endpoints
- ⚙️ **Explainable Logic**: Simple, transparent scoring algorithms

## 🛠 Tech Stack

- **Backend**: Django 4.2+
- **API**: Django REST Framework
- **Scheduler**: django-crontab
- **Database**: SQLite (default)
- **Language**: Python ≥ 3.9

## 📊 Analysis Parameters

| Parameter | Description |
|-----------|-------------|
| `clarity_score` | Average words per AI message |
| `relevance_score` | Word overlap between user and AI |
| `accuracy_score` | Penalizes fallback phrases |
| `completeness_score` | Detects resolution indicators |
| `sentiment` | Positive/Neutral/Negative tone |
| `empathy_score` | Polite and understanding language |
| `response_time_avg` | Average response time |
| `resolution` | Issue resolution status |
| `escalation` | Escalation requirement flag |
| `fallback_count` | Number of fallback responses |
| `overall_score` | Weighted average of all metrics |

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd kipps_project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://127.0.0.1:8000/` to access the application.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/conversations/upload/` | Upload chat conversation |
| `POST` | `/api/conversations/analyse/` | Analyze conversation by ID |
| `GET` | `/api/conversations/reports/` | List all analysis reports |

## 📝 Usage Examples

### Upload Conversation
```bash
POST /api/conversations/upload/
Content-Type: application/json

{
  "title": "Order Support Chat",
  "messages": [
    {"sender": "user", "message": "Hi, I need help with my order."},
    {"sender": "ai", "message": "Sure! Please share your order ID."},
    {"sender": "user", "message": "It's 12345."},
    {"sender": "ai", "message": "Thanks! Your order has been shipped."}
  ]
}
```

**Response:**
```json
{"conversation_id": 1}
```

### Run Analysis
```bash
POST /api/conversations/analyse/
Content-Type: application/json

{"conversation_id": 1}
```

**Response:**
```json
{
  "clarity_score": 0.3,
  "relevance_score": 0.0,
  "accuracy_score": 1.0,
  "completeness_score": 1.0,
  "sentiment": "neutral",
  "empathy_score": 0.0,
  "response_time_avg": 2.0,
  "resolution": true,
  "escalation": false,
  "fallback_count": 0,
  "overall_score": 0.595
}
```

## ⏰ Automated Analysis

The system includes automated daily analysis using django-crontab:

```bash
# Add cron job
python manage.py crontab add

# View active cron jobs
python manage.py crontab show

# Remove cron job
python manage.py crontab remove

# Manual analysis trigger
python manage.py analyse_new
```

## 📁 Project Structure

```
kipps_project/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
├── post_analysis/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── conversations/          # Main application
    ├── models.py
    ├── serializers.py
    ├── analysis.py         # Analysis logic
    ├── views.py
    ├── urls.py
    └── management/
        └── commands/
            └── analyse_new.py
```

## 🧮 Scoring Algorithm

- **Clarity**: `avg(words per AI message) / 20`
- **Relevance**: `intersection(user_words, ai_words) / union(user_words, ai_words)`
- **Accuracy**: `1 - (0.4 × fallback_count)`
- **Completeness**: `1.0` if resolution words detected, else `0.3`
- **Empathy**: `1.0` if empathy words present, else `0.0`
- **Sentiment**: `positive → 1.0, neutral → 0.6, negative → 0.0`
- **Overall Score**: Weighted average of all metrics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Krishna Singhal**
- B.Tech Electrical Engineering (2nd Year) From DTU.
- Focus: Frontend & Full-Stack Development, AI Integration
