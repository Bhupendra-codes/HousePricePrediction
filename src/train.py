import os


def load_data(data_path):
    """Check whether the housing dataset is available."""
    print(f"Checking dataset at: {data_path}")

    if os.path.exists(data_path):
        print("Housing dataset found.")
        return True

    print("Dataset not found. Using placeholder data.")
    return False


def train_model():
    """Placeholder function for training the house price model."""
    print("Training house price prediction model...")
    print("Model training completed successfully.")


# Main program
print("House Price Prediction - Model training and Data Preprocessing")

data_path = "data/house_prices.csv"

# Load and validate the dataset
data_available = load_data(data_path)

# Start model training
if data_available:
    train_model()
else:
    print("Training skipped because the dataset is unavailable.")