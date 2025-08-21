# 🚗 Car Price Prediction Project

<img width="885" height="588" alt="image" src="https://github.com/user-attachments/assets/04969d87-c5c2-4709-b305-8967c7d7edac" />

A machine learning project that predicts car prices using various features like mileage, age, fuel type, and more. This project uses multiple regression techniques and provides both a Jupyter notebook for analysis and a Streamlit web interface for easy predictions.

## 📊 Features

- **Data Analysis & Preprocessing**
  - Comprehensive data cleaning and preparation
  - Feature engineering and selection
  - Handling categorical variables with one-hot encoding
  - Outlier detection and treatment

- **Machine Learning Models**
  - Linear Regression
  - ElasticNet Regression with Cross-Validation
  - Feature importance analysis
  - Model performance evaluation

- **Interactive Web Interface**
  - User-friendly Streamlit application
  - Real-time price predictions
  - Input validation and error handling
  - Intuitive form controls

## 🛠️ Technologies Used

- Python 3.x
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Jupyter Notebook
- Plotly
- Seaborn

## 📋 Prerequisites

- Python 3.x
- pip package manager

## 🚀 Installation & Setup

1. Clone the repository
```bash
git clone https://github.com/moyasserelkotp/Machine-Learning-regression.git
cd linear_regression
```

2. Create and activate a virtual environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # For Unix/Linux
venv\Scripts\activate     # For Windows
```

3. Install required packages
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Jupyter Notebook
To explore the data analysis and model development:
```bash
jupyter notebook "Car Price Predection.ipynb"
```

### Streamlit Web App
To run the prediction interface:
```bash
python -m streamlit run streamlit_app.py
```

## 📱 Web Interface Features

The Streamlit web app allows users to:
- Input car details:
  - Present Price (in Lakhs)
  - Kilometers Driven
  - Number of Previous Owners
  - Car Age
  - Fuel Type (Petrol/Diesel/CNG)
  - Seller Type (Dealer/Individual)
  - Transmission (Manual/Automatic)
- Get instant price predictions
- View warnings for unusual input combinations
- Receive guidance on input ranges

## 📈 Model Performance

- R² Score: ~0.89
- Mean Absolute Error: ~0.85 Lakhs
- Root Mean Square Error: ~1.32 Lakhs

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

- **Mohamed Yasser**
  - GitHub: [@moyasserelkotp](https://github.com/moyasserelkotp)

## 🙏 Acknowledgments

- Dataset from Kaggle
- Inspired by real-world automotive pricing challenges
- Special thanks to the open-source community

## 📞 Contact

For any queries or suggestions, please reach out through:
- GitHub Issues
- [Your Professional Email]

---
⭐️ If you found this project helpful, please consider giving it a star!
