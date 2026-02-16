# Hello World Streamlit App

A simple Streamlit app that greets the user by name with a zoom-in text animation and rising balloons.

## Features

- **Hello World** heading with rocket emoji at the top
- **Text input** for your name
- **Personalized greeting** — when you enter a name, the app shows "Hello, &lt;name&gt;!" in large, centered text
- **Zoom-in animation** — the greeting zooms in from the background
- **Balloon animation** — after the text animation, balloons rise from the bottom of the screen
- Animations replay every time you change the text in the input box

## Prerequisites

- Python 3.8+
- pip

## Installation

1. Clone or download this project and open a terminal in the project folder.

2. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the App

From the project directory, run:

```bash
streamlit run app.py
```

If the `streamlit` command is not found (e.g. Scripts folder not on PATH), use:

```bash
python -m streamlit run app.py
```

The app will open in your browser at **http://localhost:8501**.

## Project Structure

```
Streamlit apps/
├── app.py           # Main Streamlit application
├── requirements.txt # Python dependencies (Streamlit)
└── README.md        # This file
```

## License

Use and modify as you like.
