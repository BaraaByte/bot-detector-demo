# 🤖 Bot Detector Demo

A real-time bot detection system that analyzes mouse movement patterns to distinguish between human and automated behavior. This demo showcases how machine learning techniques can identify bots based on behavioral biometrics.

## 🚀 Features

- **Real-time Analysis**: Tracks mouse movements and analyzes them instantly
- **Behavioral Biometrics**: Uses entropy, path directness, and movement consistency to detect bots
- **Interactive Demo**: Web-based interface with visual feedback
- **Session Management**: Tracks user sessions with unique IDs
- **Detailed Logging**: Activity log showing detection results and reasoning

## 🛠️ Technologies Used

- **Backend**: Python Flask server
- **Frontend**: HTML5 Canvas with JavaScript
- **Analysis**: Mathematical algorithms for pattern recognition
- **Communication**: RESTful API with CORS support

## 📋 Prerequisites

- Python 3.7+
- Modern web browser with JavaScript enabled

## 🔧 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/BaraaByte/bot-detector-demo.git
   cd bot-detector-demo
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

1. **Start the Flask server:**
   ```bash
   python detector.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5000/index.html
   ```

3. **Move your mouse naturally in the blue canvas area:**
   - Try moving in curves vs. straight lines
   - The system will analyze your behavior in real-time
   - Results appear in the detection status panel

## 🔍 How It Works

The bot detection algorithm analyzes several behavioral patterns:

- **Movement Entropy**: Humans exhibit more varied movement speeds than bots
- **Path Directness**: Bots often move in perfect straight lines
- **Speed Variance**: Automated movements have consistent timing
- **Collinearity Detection**: Checks for perfectly straight movement patterns

### Detection Criteria

- **Bot Score > 60**: Classified as bot
- **Bot Score 30-60**: Suspicious behavior
- **Bot Score < 30**: Human-like behavior

## 📁 Project Structure

```
bot-detector-demo/
├── detector.py          # Flask server with bot detection logic
├── index.html          # Web interface
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🔌 API Endpoints

- `POST /track` - Send mouse movement data for analysis
- `POST /reset/<session_id>` - Reset session data
- `GET /health` - Server health check

## 🎮 Demo Instructions

1. **Human Behavior**: Move your mouse naturally with curves and varying speeds
2. **Bot Simulation**: Try drawing perfect straight lines or moving uniformly
3. **Reset**: Click the reset button to start a new session

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## ⚠️ Disclaimer

This is a demonstration project for educational purposes. Bot detection in production environments requires more sophisticated techniques and should consider ethical implications.

## 🙋‍♂️ Support

If you have questions or issues:
- Check the activity log in the web interface for error messages
- Ensure the Flask server is running on port 5000
- Verify that your browser allows JavaScript execution

---

**Made with ❤️ for cybersecurity education**</content>
<parameter name="filePath">/media/Programming/Projects/My-Own/Experiments/bot-detector-demo/README.md