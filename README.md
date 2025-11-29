# DriveMate - Personal Vehicle Assistant

A modern, AI-powered vehicle assistant built with Streamlit and Google Gemini AI.

## Features

- 🚗 **Smart Vehicle Assistance**: Get help with maintenance, fuel efficiency, and route optimization
- 🎨 **Modern UI**: Beautiful dark theme with yellow accents and animations
- 🤖 **AI-Powered**: Powered by Google Gemini AI for intelligent responses
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Installation

1. **Extract the zip file** to your desired location
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up your Gemini API key**:
   - Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a `.env` file in the project directory
   - Add your API key: `GEMINI_API_KEY=your_api_key_here`

## Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

- Ask questions about vehicle maintenance
- Get fuel efficiency tips
- Request route optimization advice
- Chat with your AI vehicle assistant

## Project Structure

- `app.py` - Main Streamlit application
- `chatbot.py` - AI chatbot logic using Google Gemini
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Support

For issues or questions, please check the documentation or contact support.

