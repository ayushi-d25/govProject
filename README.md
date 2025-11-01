# 🌾 Agriculture Spices Chatbot

A modern, AI-powered chatbot built with **FastAPI** and **Google Gemini AI** that provides intelligent insights about Indian spices production data (2008-2015). Ask questions in natural language and get detailed answers about area, production, and productivity statistics.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- 🤖 **AI-Powered Responses** - Leverages Google Gemini 2.0 Flash for intelligent query processing
- 📊 **Real Dataset** - Contains actual Indian spices production data from 2008-2015
- 💬 **Natural Language Queries** - Ask questions in plain English
- 🎨 **Beautiful UI** - Modern, responsive design with dark mode support
- ⚡ **Fast & Lightweight** - Built with FastAPI for high performance
- 🔒 **Secure** - Environment variable based configuration

## 📸 Screenshots

```
┌─────────────────────────────────────────┐
│  🌾 Irrigation Area Chatbot             │
│  Ask about irrigated area (2008-10)     │
└─────────────────────────────────────────┘

User: What is chili production in 2009-10?
Bot: The chili production in 2009-10 was 1202.94 
     thousand tonnes.
     Confidence: 95% • Source: Spices Dataset
```

## 🗂️ Project Structure

```
newGovProj/
├── 📄 main.py                    # FastAPI application & core logic
├── 📄 requirements.txt           # Python dependencies
├── 📄 .env                       # Environment variables (not in repo)
├── 📄 .gitignore                 # Git ignore rules
├── 📄 README.md                  # Project documentation
├── 📊 RAW_XLS_TEXT.xls          # Spices production dataset
├── 🧪 test_gemini.py            # Gemini API test script
├── 🧪 quick_test.py             # Quick functionality tests
├── 🧪 list_models.py            # List available Gemini models
│
└── 📁 templates/                 # HTML templates
    ├── index.html                # Main chat interface
    └── results.html              # Results display (legacy)
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ayushi-d25/govProject.git
   cd govProject
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```bash
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the application**
   ```bash
   python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

5. **Open your browser**
   
   Navigate to: [http://localhost:8000](http://localhost:8000)

## 📦 Dependencies

```txt
fastapi          # Web framework
uvicorn          # ASGI server
jinja2           # Template engine
pandas           # Data manipulation
xlrd             # Excel file reading
google-generativeai  # Gemini AI SDK
python-dotenv    # Environment variable management
```

## 💡 Usage Examples

### Example Queries

1. **Production Data**
   ```
   "What is the chili production in 2009-10?"
   "Show me turmeric production trends"
   ```

2. **Area Statistics**
   ```
   "Compare garlic area between 2008 and 2014"
   "Which spice has the largest cultivation area?"
   ```

3. **Productivity Insights**
   ```
   "What's the productivity of pepper?"
   "Compare cumin productivity across years"
   ```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Google Gemini API key | ✅ Yes |

### Model Configuration

The app uses `gemini-2.0-flash-exp` by default. To change the model, edit `main.py`:

```python
MODEL = genai.GenerativeModel("gemini-2.0-flash-exp")
```

## 📊 Dataset Information

The dataset contains information about **18 spices** including:

- 🌶️ Chilies
- 🧄 Garlic  
- 🟡 Turmeric
- 🫚 Ginger
- 🌿 Coriander
- And 13 more...

**Data Columns:**
- Area (in '000 hectares)
- Production (in '000 tonnes)
- Productivity (tonnes/hectare)
- Years: 2008-09 to 2014-15

## 🛠️ Development

### Running Tests

```bash
# Test Gemini API connection
python test_gemini.py

# Quick functionality test
python quick_test.py

# List available models
python list_models.py
```

### Debug Mode

The application includes a debug endpoint:
```
GET http://localhost:8000/__debug
```

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Main chat interface |
| `POST` | `/ask` | Submit a question |
| `GET` | `/__debug` | Debug information |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Google Gemini AI** for powering the intelligent responses
- **FastAPI** for the amazing web framework
- **Indian Agriculture Data** for the spices production dataset

## 📧 Contact

**Ayushi** - [@ayushi-d25](https://github.com/ayushi-d25)

Project Link: [https://github.com/ayushi-d25/govProject](https://github.com/ayushi-d25/govProject)

---

<div align="center">
  Made with ❤️ and 🤖 AI
  <br>
  <sub>Powered by Google Gemini</sub>
</div>
