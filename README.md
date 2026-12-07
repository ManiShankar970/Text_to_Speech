# 🗣️ Text to Voice Generator

A simple and interactive **Text-to-Speech (TTS) Web Application** built using Python, Streamlit, and the ElevenLabs API. This application converts user-entered text into natural-sounding speech and allows users to listen to and download the generated audio in MP3 format.

## 🚀 Project Overview

The Text to Voice Generator allows users to enter any text and convert it into realistic human-like speech using the ElevenLabs Text-to-Speech API.

The application provides a simple user interface where users can:
- Enter text in a text area.
- Generate natural-sounding voice output.
- Listen to the generated speech directly in the application.
- Download the generated audio as an MP3 file.

## Deployment URL:
 https://texttospeech-smartone.streamlit.app/  

## ✨ Features

- **Text-to-Speech Conversion:** Converts written text into spoken audio.
- **AI-Powered Voice Generation:** Uses the ElevenLabs API for realistic voice generation.
- **Interactive UI:** Built with Streamlit for a simple and user-friendly experience.
- **Audio Playback:** Listen to generated speech directly in the application.
- **Audio Download:** Download generated speech in MP3 format.
- **API Key Security:** Uses environment variables to protect the ElevenLabs API key.
- **Input Validation:** Checks for empty text and missing API credentials.
- **Loading Indicator:** Displays a progress indicator while generating audio.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| ElevenLabs API | AI-powered text-to-speech conversion |
| Requests | Sending HTTP requests to the API |
| Python-dotenv | Managing environment variables |

## 📂 Project Structure

```text
Text-to-Voice-Generator/
│
├── app.py              # Main Streamlit application
├── .env                # Stores ElevenLabs API key
├── .gitignore          # Prevents sensitive files from being uploaded
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Text-to-Voice-Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd Text-to-Voice-Generator
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure ElevenLabs API Key

- Create an account on [ElevenLabs](https://elevenlabs.io/).
- Generate your API key from your ElevenLabs account.
- Create a `.env` file in the project root directory.
- Add your API key:

```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key
```

**Important:** Never share or upload your actual API key to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 📦 Requirements

Create a `requirements.txt` file with the following dependencies:

```text
streamlit
requests
python-dotenv
```

## 🔄 How It Works

1. The user enters text into the Streamlit text area.
2. The application checks whether the ElevenLabs API key is available.
3. It validates the entered text.
4. The application sends an HTTP POST request to the ElevenLabs Text-to-Speech API.
5. The API processes the text and generates speech audio.
6. The generated audio is saved as an MP3 file.
7. Streamlit displays an audio player.
8. The user can listen to and download the generated speech.

## 🎧 Application Output

The application generates an MP3 audio file that can be:
- Played directly in the browser.
- Downloaded to the local device.
- Used for listening to the converted text.

## 🔐 Security

- API credentials are stored in a `.env` file.
- Environment variables are loaded using `python-dotenv`.
- The API key should never be committed to a public repository.
- Add `.env` to `.gitignore`.

Example `.gitignore`:

```text
.env
__pycache__/
*.pyc
```

## 🔮 Future Enhancements

- Add multiple AI voice options.
- Support different languages and accents.
- Provide adjustable speech speed and pitch.
- Add voice customization settings.
- Support additional audio formats.
- Improve the application interface.
- Add text file upload functionality.

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/ManiShankar970

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with ❤️ using Python, Streamlit, and ElevenLabs AI.**
