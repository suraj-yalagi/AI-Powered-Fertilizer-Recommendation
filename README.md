# AI-Powered Fertilizer Recommendation Web App

A complete web application that uses machine learning to recommend the best fertilizer based on soil conditions, crop type, and environmental factors.

## Features

- 🤖 **AI-Powered Predictions**: Uses Random Forest Classifier for accurate fertilizer recommendations
- 🌾 **Comprehensive Input**: Considers district, soil color, crop type, NPK levels, pH, rainfall, and temperature
- 🎨 **Modern UI**: Beautiful, responsive design with smooth animations
- 📊 **Real-time Recommendations**: Instant predictions with confidence scores
- 📺 **Educational Links**: Provides tutorial links for recommended fertilizers

## Dataset

The application uses a dataset containing:
- District information
- Soil characteristics (color, NPK levels, pH)
- Environmental factors (rainfall, temperature)
- Crop types
- Recommended fertilizers with tutorial links

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure the dataset file is in the root directory**:
   - `Crop and fertilizer dataset.csv`

## Deployment

This app is ready to deploy to various platforms! See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

### Quick Deploy Options:

- **Render** (Recommended - Free tier): Connect GitHub repo and deploy
- **Railway**: Fast deployments with $5 free credit monthly
- **PythonAnywhere**: Free tier available, easy setup
- **Heroku**: Reliable platform (paid plans available)
- **Vercel**: Serverless deployment option

For step-by-step instructions, check [DEPLOYMENT.md](DEPLOYMENT.md).

## Usage

1. **Train the model** (first time only, or to retrain):
   ```bash
   python train_model.py
   ```
   This will create:
   - `fertilizer_model.pkl` - The trained ML model
   - `label_encoders.pkl` - Encoders for categorical variables

2. **Run the Flask application**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

4. **Fill in the form** with your soil and crop information:
   - Select your district
   - Choose soil color
   - Select crop type
   - Enter NPK levels (Nitrogen, Phosphorus, Potassium)
   - Enter pH level
   - Enter rainfall and temperature data

5. **Get your recommendation** by clicking "Get Recommendation"

## Project Structure

```
.
├── app.py                          # Flask application
├── train_model.py                  # Model training script
├── templates/
│   └── index.html                  # Frontend HTML
├── static/
│   ├── css/
│   │   └── style.css              # Styling
│   └── js/
│       └── script.js              # Frontend JavaScript
├── Crop and fertilizer dataset.csv # Dataset
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Model Details

- **Algorithm**: Random Forest Classifier
- **Features**: District, Soil Color, Crop, Nitrogen, Phosphorus, Potassium, pH, Rainfall, Temperature
- **Target**: Fertilizer recommendation
- **Accuracy**: Model accuracy is displayed during training

## API Endpoints

- `GET /` - Main application page
- `GET /api/districts` - Get list of available districts
- `GET /api/crops` - Get list of available crops
- `GET /api/soil-colors` - Get list of available soil colors
- `POST /api/predict` - Get fertilizer recommendation

### Predict API Request Format

```json
{
  "district": "Kolhapur",
  "soil_color": "Black",
  "nitrogen": 75,
  "phosphorus": 50,
  "potassium": 100,
  "ph": 6.5,
  "rainfall": 1000,
  "temperature": 20,
  "crop": "Sugarcane"
}
```

### Predict API Response Format

```json
{
  "success": true,
  "fertilizer": "Urea",
  "link": "https://youtu.be/2t5Am0xLTOo",
  "confidence": "High"
}
```

## Technologies Used

- **Backend**: Flask (Python)
- **Machine Learning**: scikit-learn (Random Forest)
- **Frontend**: HTML5, CSS3, JavaScript
- **Data Processing**: pandas, numpy

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Future Enhancements

- Add probability scores for recommendations
- Include fertilizer dosage recommendations
- Add historical prediction tracking
- Implement user accounts and saved recommendations
- Add data visualization for soil parameters

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Support

For issues or questions, please open an issue on the repository.

