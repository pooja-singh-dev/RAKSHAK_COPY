"""
RAKSHAK 360 - Module 1: SafeBrowse
Phishing URL Detection using Random Forest Classifier
Team: RAKSHAK 360 | DDU Gorakhpur | CSE Final Year Project 2026
"""

# Importing required libraries
import pandas as pd  # Used to handle dataset in table format (rows and columns)
import re  # Used for Regular Expression - to search for patterns like IP address in URL
import pickle  # Used to save the trained model to a file, so we don't need to train it again
from sklearn.ensemble import RandomForestClassifier  # Our ML Model - Random Forest
from sklearn.model_selection import train_test_split  # Used to split data into Training and Testing
from sklearn.metrics import accuracy_score, classification_report  # Used to measure how good our model is

def extract_features(url: str) -> list:
    """
    This function takes one URL as input and converts it into numbers.
    WHY? Because Machine Learning models cannot understand text directly.
    They only understand numbers. So we convert each URL into 6 numbers (features).
    """
    return [
        len(url),  # Feature 1: URL Length. WHY? Phishing URLs are usually very long because attackers hide many fake words in them.
        1 if '@' in url else 0,  # Feature 2: Presence of '@'. WHY? In http://google.com@fraud.com, browser ignores everything before '@' and opens fraud.com. So '@' = High Risk.
        1 if url.startswith('https') else 0,  # Feature 3: HTTPS Protocol. WHY? Real bank sites always use https. Phishing sites often use only 'http'.
        url.count('.'),  # Feature 4: Number of Dots. WHY? Phishing URLs have many sub-domains. More dots = More suspicious.
        url.count('-'),  # Feature 5: Number of Hyphens. WHY? Attackers use hyphens to create fake domains like google-login-verify.com.
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0  # Feature 6: IP Address Present. WHY? Normal sites use name like google.com. If URL has IP like 192.168.1.1, it means attacker is hiding the real domain.
    ]

def main():
    # Step 1: Load the Dataset - 11,000 Real URLs
    print("Loading Dataset...")
    dataset_url = "https://huggingface.co/datasets/Rachnasp/phishinglegitimateurl/resolve/main/Phishing_Legitimate_full.csv"
    df = pd.read_csv(dataset_url)
    print(f"Dataset Loaded Successfully | Total Samples: {len(df)}")

    # Step 2: Dataset is already Feature-Engineered
    # WHY? This dataset does not contain raw URLs. It already contains numeric features
    # like UrlLength, NumDots, NumDash, etc. So we do NOT need to extract features again.
    # We directly use these features for training.
    print("Performing Feature Extraction...")
    print("Dataset is already feature-engineered, using direct features.")
    
    # X = All columns except 'id' (serial number) and 'CLASS_LABEL' (answer)
    # WHY drop 'id'? Because 'id' is just a serial number like 1,2,3 - it has no meaning for prediction.
    X = df.drop(columns=['id', 'CLASS_LABEL'])
    # y = The answer column - CLASS_LABEL (0 = Safe, 1 = Phishing)
    y = df['CLASS_LABEL']
    # Step 3: Split Dataset - 80% Training, 20% Testing
    # WHY? If we test on same data it studied, it will just memorize. 20% hidden data acts like a real exam.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"Training Set: {len(X_train)} | Testing Set: {len(X_test)}")

    # Step 4: Model Training - Random Forest
    # WHY Random Forest? It uses 100 Decision Trees and takes majority voting, so high accuracy and no overfitting.
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)  # fit() means - Learn from Training Data

    # Step 5: Model Evaluation
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print("\nClassification Report:\n", classification_report(y_test, predictions))

    # Step 6: Save the Trained Model - So backend can use it without training again
    with open('phishing_model.pkl', 'wb') as file:
        pickle.dump(model, file)
    print("Model Saved Successfully: phishing_model.pkl")

    
        # Step 7: Inference - Test on a Real Example from Test Set
    # WHY? Since this dataset has no raw URLs, we test on one sample from our Test Set.
    # We take the first test sample and ask the model to predict it.
    sample = X_test.iloc[[0]]  # Take first test sample
    actual_label = y_test.iloc[0]  # Its real answer
    result = model.predict(sample)
    status = "PHISHING DETECTED - High Risk" if result[0] == 1 else "SAFE - Legitimate URL"
    print(f"\nTest Sample Prediction: {status}")
    print(f"Actual Label: {'PHISHING' if actual_label == 1 else 'SAFE'}")
    print("Inference Test Completed Successfully!")
# This line means - Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
