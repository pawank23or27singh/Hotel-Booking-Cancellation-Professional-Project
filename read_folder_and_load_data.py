import os
import pandas as pd

# Set the project root folder and data folder paths
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(PROJECT_ROOT, 'data')
CSV_FILE = os.path.join(DATA_FOLDER, 'hotel_booking.csv')


def list_data_folder():
    """List files in the data folder."""
    if not os.path.exists(DATA_FOLDER):
        raise FileNotFoundError(f'Data folder not found: {DATA_FOLDER}')

    files = os.listdir(DATA_FOLDER)
    print('Files in data folder:')
    for filename in files:
        print(' -', filename)
    return files


def load_hotel_booking_data():
    """Load the hotel booking CSV into a pandas DataFrame."""
    if not os.path.exists(CSV_FILE):
        raise FileNotFoundError(f'CSV file not found: {CSV_FILE}')

    df = pd.read_csv(CSV_FILE)
    print(f'Loaded {len(df)} rows from {CSV_FILE}')
    return df


def main():
    list_data_folder()
    df = load_hotel_booking_data()
    print('\nDataFrame columns:')
    print(df.columns.tolist())
    print('\nFirst 5 rows:')
    print(df.head())


if __name__ == '__main__':
    main()
