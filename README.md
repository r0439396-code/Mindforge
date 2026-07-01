# 🧠 MindForge - Free AI API Platform

**MindForge** is a completely free, open-source AI API platform. Get unlimited access to powerful AI models with zero cost, zero limits, zero complications.

**Everything is FREE. Forever.** 🚀

## ✨ Features

### 🤖 Free AI APIs
- Chatbot & Conversational AI
- Text Classification
- Predictive Analytics
- Recommendations Engine
- Image Analysis & Vision
- Sentiment Analysis
- Time Series Forecasting
- Anomaly Detection

### 📊 Developer Tools
- Simple REST API
- Real-time WebSocket support
- Comprehensive documentation
- Code examples (Python, JavaScript, cURL)
- Community forum
- Open-source contributions

### 🎯 Platform Features
- Free sign-up (no credit card required)
- Instant API key generation
- Unlimited API requests
- Usage dashboard
- Community contributions welcome
- Self-hosted or cloud deployment

## 🚀 Quick Start

### Prerequisites
```bash
- Python 3.8+
- Node.js 14+
- Docker (optional)
```

### Installation

```bash
# Clone the repository
git clone https://github.com/r0439396-code/Mindforge.git
cd Mindforge

# Install Python dependencies
pip install -r backend/requirements.txt

# Run the API server
python backend/app.py
```

### First API Call

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, MindForge!"}'
```

## 📚 API Endpoints

| Endpoint | Method | Description | Free? |
|----------|--------|-------------|-------|
| `/api/chat` | POST | Conversational AI | ✅ Yes |
| `/api/classify` | POST | Text classification | ✅ Yes |
| `/api/predict` | POST | Make predictions | ✅ Yes |
| `/api/analyze` | POST | Sentiment analysis | ✅ Yes |
| `/api/recommend` | POST | Get recommendations | ✅ Yes |
| `/api/forecast` | POST | Time series forecast | ✅ Yes |
| `/api/detect-anomaly` | POST | Find anomalies | ✅ Yes |
| `/api/image-analysis` | POST | Analyze images | ✅ Yes |
| `/api/health` | GET | System status | ✅ Yes |

## 🐳 Docker Support

```bash
# Build image
docker build -t mindforge .

# Run container
docker run -p 5000:5000 mindforge

# Or use docker-compose
docker-compose up
```

## 💻 Local Development

```bash
# Backend
cd backend
pip install -r requirements.txt
python app.py

# Frontend (optional)
cd frontend
npm install
npm start
```

## 📖 Documentation

- [API Documentation](./docs/API.md)
- [Deployment Guide](./docs/DEPLOYMENT.md)
- [Contributing Guide](./docs/CONTRIBUTING.md)
- [Examples](./examples/)

## 🎯 Why MindForge?

✅ **Completely Free** - No hidden costs, ever
✅ **Unlimited** - No rate limits, use as much as you want
✅ **Open Source** - See the code, contribute, improve it
✅ **Privacy First** - Your data stays yours
✅ **Community Driven** - Built by developers, for developers
✅ **Easy Integration** - Works with any language/framework
✅ **Always Improving** - Regular updates & new features
✅ **No Registration Required** - Use immediately

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](./CONTRIBUTING.md)

## 📝 License

MIT License - See [LICENSE](./LICENSE)

## 💬 Community

- **Issues**: Report bugs
- **Discussions**: Share ideas
- **Pull Requests**: Contribute code

---

**Made with ❤️ by the MindForge Community**

*No cost. No limits. Just AI.* 🧠✨