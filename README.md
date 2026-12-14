# 🌦️ Weather Report App

A responsive Weather Report Application built using **Python Flask, HTML, CSS, and JavaScript**. It allows users to search for cities in India and view current weather information using the Open-Meteo API.

## ✨ Features

- Search weather by Indian city name
- Current temperature
- Feels-like temperature
- Humidity
- Wind speed
- Precipitation
- Weather condition and icons
- Automatic local date and time display
- Dark and light theme toggle
- Loading spinner while fetching weather data
- Responsive user interface
- Animated particle background
- Error handling for invalid city names and API connection issues

## 🛠️ Technologies Used

- **Python** – Backend programming
- **Flask** – Python web framework
- **HTML5** – Webpage structure
- **CSS3** – Styling and responsive design
- **JavaScript** – Frontend interactions
- **Open-Meteo API** – Weather data and geocoding
- **Requests** – HTTP API communication
- **JSON** – Data exchange
- **Vite, Motion and VGPU** – Background animation

## 🔄 How It Works

1. User enters an Indian city name.
2. Flask sends a request to the Open-Meteo Geocoding API.
3. The API returns the city's latitude and longitude.
4. Flask uses those coordinates to request current weather information.
5. The API returns weather data in JSON format.
6. Flask processes the response and displays the weather information on the webpage.

## 📂 Project Structure


weather-app/
│
├── app.py
├── requirements.txt
├── package.json
├── vite.config.js
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    ├── js/
    │   ├── script.js
    │   └── animation.js
    │
    └── dist/
        └── animation.js
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd weather-app
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install frontend dependencies

```bash
npm install
```

### 5. Build the animation

```bash
npm run build
```

### 6. Run the Flask application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000/
```

## 🌐 API Integration

This project uses the free Open-Meteo API.

- **Geocoding API:** Finds city coordinates.
- **Weather Forecast API:** Retrieves current weather information.

Website: https://open-meteo.com/

## 🎯 Learning Outcomes

Through this project, I learned:

- Python Flask application development
- REST API integration
- HTTP GET requests
- JSON response handling
- Connecting frontend and backend
- Error handling in Python
- Building a responsive user interface
- Working with JavaScript animations

## 👨‍💻 Developer

Developed as a personal project to improve my Python Full Stack Development skills.

## 📄 License

This project is open-source and available for learning and educational purposes.