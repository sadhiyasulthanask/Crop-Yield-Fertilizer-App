# Crop Yield Prediction and Fertilizer Analytics App

## About the Project

This project was developed as part of my 3-credit academic subject, Introduction to Data Science (IDS). The main idea is to use machine learning to predict crop yield and suggest a fertilizer based on the given agricultural inputs.

The application has two main sections: Crop Yield Prediction and Fertilizer Recommendation. I used separate datasets and trained different machine learning models for these tasks.

**Live Application:** https://crop-yield-fertilizer-app.streamlit.app/

**GitHub Repository:** https://github.com/sadhiyasulthanask/Crop-Yield-Fertilizer-App

## Project Objectives

Through this project, I wanted to understand how machine learning can be applied to an agricultural problem.

While working on it, I learned how to:
- Explore a dataset and understand its columns and values.
- Clean and prepare data before training a model.
- Convert categorical data into a format suitable for machine learning.
- Train different models and compare their performance.
- Evaluate models using appropriate metrics.
- Save trained models and use them in a Streamlit application.
- Connect the prediction models to a user interface and deploy the application.

## Application Modules

### 1. Crop Yield Prediction

This module predicts the expected crop yield using inputs such as country, crop type, year, average rainfall, pesticide usage, and average temperature.

I trained and compared three regression models:
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

After comparing their performance using R² score and Mean Absolute Error (MAE), I selected **Random Forest Regressor** for the application because it performed best among the three models on the random train-test split.

The selected model achieved:
- R² Score: 0.9875
- MAE: 3461.19
- RMSE: 9533.50

### 2. Fertilizer Recommendation

This module predicts a fertilizer based on the provided soil and crop details. The inputs include temperature, humidity, moisture, soil type, crop type, and NPK values (Nitrogen, Potassium, and Phosphorous).

For this task, I trained and compared three classification models:
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors (KNN)

I compared the models using accuracy and macro F1 score. The **Decision Tree Classifier** performed best in the cross-validation comparison, so I selected it for the application.

Its evaluation results were:
- Accuracy: 0.98
- Macro F1 Score: 0.9695

## Datasets

**Crop Yield Dataset**

Source: [Kaggle – Crop Yield Prediction Dataset](https://www.kaggle.com/datasets/patelris/crop-yield-prediction-dataset)

The dataset contains agricultural information such as area, crop type, year, rainfall, pesticide usage, temperature, and crop yield.

**Fertilizer Dataset**

Source: [Hugging Face – Fertilizer Prediction Dataset](https://huggingface.co/datasets/kaifahmad/Fertilizer-Prediction)

This dataset contains soil and crop-related details, along with fertilizer labels.

## Machine Learning Workflow

For the crop yield prediction task, I removed the unnecessary column, separated the input features and target variable, and converted the categorical columns using one-hot encoding. I then trained and evaluated the regression models.

For fertilizer recommendation, I separated the input columns and fertilizer label. I used a preprocessing pipeline to encode the categorical features and trained the classification models.

After comparing the results, I saved the selected models using Joblib and integrated them into the Streamlit application.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit
- Google Colab
- Git and GitHub

## Project Structure

```text
Crop-Yield-Fertilizer-App/
│
├── app.py
├── crop_yield_model_compressed.pkl
├── crop_features.pkl
├── crop_options.pkl
├── fertilizer_model.pkl
├── requirements.txt
└── README.md
```

## Application Deployment

The application was developed and tested using Google Colab and deployed through Streamlit Community Cloud. The source code and required model files are maintained in the GitHub repository.

The deployed application can be accessed here:

[Crop Yield Prediction and Fertilizer Analytics App](https://crop-yield-fertilizer-app.streamlit.app/)

## How to Run the Application Locally

Follow these steps to run AgriSense on your local machine.

**1. Clone the repository**

```bash
git clone https://github.com/sadhiyasulthanask/Crop-Yield-Fertilizer-App.git
```

**2. Navigate to the project directory**

```bash
cd Crop-Yield-Fertilizer-App
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

After executing the command, Streamlit will provide a local URL (usually `http://localhost:8501`) in your terminal. Open that URL in your web browser to access AgriSense.

## Limitations

- The crop yield model performs differently when tested on countries that were not included in its training data.
- The fertilizer dataset contains only 99 records, so its predictions should be treated as outputs of an academic prototype rather than scientifically validated fertilizer prescriptions.
- Actual fertilizer selection should be based on proper soil testing and advice from agricultural experts.

## Future Improvements

- Use larger and more diverse agricultural datasets.
- Improve model performance on unseen locations.
- Add more crop and soil-related features.
- Test the application with additional real-world data.

## Author

**Sadhiya Sulthana**  
B.Tech – Artificial Intelligence and Machine Learning  
RGUKT Srikakulam

[GitHub Profile](https://github.com/sadhiyasulthanask)
## Future Improvements

- Test the models with more diverse datasets.
- Improve model performance on unseen data.
- Add more crop and fertilizer recommendations.
- Improve the application based on user feedback.


