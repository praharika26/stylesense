# StyleSense AI 👗✨

**Your Personal AI Fashion Stylist**

StyleSense AI is an intelligent fashion advisor that analyzes your unique features and provides personalized styling recommendations. By leveraging computer vision for skin tone analysis and the powerful LLaMA 3.3 70B model via Groq, it suggests improved outfits, color palettes, and accessories tailored just for you.

![StyleSense Demo](https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&q=80&w=800)

## 🚀 Features

- **Skin Tone Analysis**: Automatically detects your skin tone using OpenCV computer vision algorithms.
- **AI-Powered Recommendations**: Generates detailed fashion advice using Groq's high-performance LLaMA 3.3 model.
- **Personalized Styling**: Takes into account your gender and the specific occasion (Casual, Formal, Party, Wedding).
- **Color Palette Generation**: Suggests hex color codes that complement your skin tone.
- **Modern UI**: A sleek, responsive interface designed with a "Pink & White" aesthetic.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **AI/LLM**: Groq API (LLaMA 3.3-70b-versatile)
- **Computer Vision**: OpenCV, NumPy, Pillow
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with Google Fonts (Outfit, Playfair Display)

## 📋 Prerequisites

Before running the application, ensure you have:

- Python 3.8+ installed
- A [Groq API Key](https://console.groq.com/)

## 🔧 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/nickthelegend/stylesense.git
    cd stylesense
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

## 🏃‍♂️ Usage

1.  **Start the Flask server**:
    ```bash
    python app.py
    ```

2.  **Access the application**:
    Open your web browser and go to: `http://localhost:5050`

3.  **Get Styled**:
    - Upload a clear photo of your face.
    - Select your Gender and the Occasion.
    - Click **"Generate Recommendations"**.
    - View your personalized style advice and color palette!

## 📂 Project Structure

```
stylesense/
├── app.py              # Main Flask application & logic
├── requirements.txt    # Python dependencies
├── .env                # API keys (not committed)
├── static/
│   ├── css/            # Stylesheets
│   ├── js/             # Frontend scripts
│   └── uploads/        # Temporary storage for uploaded photos
├── templates/
│   └── index.html      # Main HTML interface
└── ROADMAP.md          # Project development plan
```

## 🚀 Deployment (Vercel)

This project is configured for easy deployment on [Vercel](https://vercel.com).

1.  **Fork** this repository to your GitHub account.
2.  **Log in** to Vercel and **Add a New Project**.
3.  **Import** your forked repository.
4.  In the **Environment Variables** section, add:
    - `GROQ_API_KEY`: Your Groq API Key.
5.  Click **Deploy**.

Vercel will automatically detect the Python configuration and deploy your app.

## 🤝 Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).