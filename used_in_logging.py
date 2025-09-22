import pandas as pd
import os
import time
from sqlalchemy import create_engine
import logging

# Ensure logging directory exists
os.makedirs("logging", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logging/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# Create SQLite engine
engine = create_engine('sqlite:///fraud_detection.db')

def ingest_db(df, table_name, engine):
    '''Ingest the dataframe into the database table'''
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    logging.info(f"✅ Successfully ingested {table_name} into database")

def load_raw_data():
    '''Load all CSVs from fraud/ folder and ingest into DB'''
    start = time.time()
    for file in os.listdir('fraud'):
        if file.endswith(".csv"):  # only process CSVs
            file_path = os.path.join('fraud', file)
            table_name = os.path.splitext(file)[0]
            
            logging.info(f"📥 Loading file: {file_path}")
            df = pd.read_csv(file_path)
            ingest_db(df, table_name, engine)
    
    end = time.time()
    total_time = (end - start) / 60
    logging.info("-------------- Ingestion Complete -------------")
    logging.info(f"⏱ Total Time Taken: {total_time:.2f} minutes")

if __name__ == '__main__':
    load_raw_data()