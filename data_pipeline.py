'''
==============================================================================
Program ini dibuat untuk melakukan ETL (Extract, Transform, Load) data dari
database PostgreSQL ke Elasticsearch menggunakan Apache Airflow.
==============================================================================
'''

import datetime as dt
import pandas as pd
import psycopg2

from datetime import timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from elasticsearch import Elasticsearch, helpers

def fetch_from_postgres():
    '''
    Fungsi ini menghubungkan ke database PostgreSQL, mengekstrak data dari tabel
    "table_m3", dan menyimpan data tersebut ke dalam file CSV bernama "raw_data.csv".

    Parameter koneksi PostgreSQL:
    - Host: postgres
    - Database: airflow
    - User: airflow
    - Password: airflow
    - Port: 5432

    Return: Sebuah file CSV bernama "raw_data.csv" yang berisi data dari tabel
    "table_m3".
    '''
    

    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow",
        port=5432
    )

    query = "SELECT * FROM table_m3;"
    df = pd.read_sql(query, conn)
    conn.close()

    df.to_csv("/opt/airflow/dags/raw_data.csv", index=False)

def data_cleaning():
    '''
    Fungsi ini melakukan pembersihan dan transformasi data pada file CSV
    "raw_data.csv". Proses pembersihan meliputi penyesuaian nama kolom,
    penghapusan duplikasi, perbaikan tipe data, handle missing values, dan
    standarisasi kategori.

    - Input: File CSV bernama "raw_data.csv".
    - Output: File CSV bernama "cleaned_data.csv"
      yang berisi data yang telah dibersihkan.
    '''

    df = pd.read_csv("/opt/airflow/dags/raw_data.csv")
    # Lowercase
    df.columns=[x.lower() for x in df.columns]

    # Drop duplicate
    df = df.drop_duplicates()

    # Perbaikan tipe data
    df['time_of_purchase'] = pd.to_datetime(df['time_of_purchase'], errors='coerce')
    # Perbaikan format pada kolom purchase_amount
    df['purchase_amount'] = (
        df['purchase_amount']
        .str.replace('$', '', regex=False)
        .str.strip()
        .astype(float)
    )
    # Standardisasi kategori pada kolom purchase_category
    df["purchase_category"] = (
        df["purchase_category"]
        .astype(str)
        .str.strip()
        .str.replace("Packages)", "Packages", regex=False)
        .str.replace(
            "Travel & Leisure (Flights",
            "Travel & Leisure (Flights)",
            regex=False
        )
    )

    # Handle missing values
    num_cols = df.select_dtypes(include="number").columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median()) 

    # Handle Missing Value with imputation
    df["social_media_influence"] = df["social_media_influence"].fillna("No Influence")
    df["engagement_with_ads"] = df["engagement_with_ads"].fillna("No Engagement")

    df.to_csv("/opt/airflow/dags/cleaned_data.csv", index=False)


def load_to_elasticsearch():
    '''
    Fungsi ini memuat data yang telah dibersihkan dari file CSV ke dalam indeks
    "ecommerce_data" di Elasticsearch.
    Parameter koneksi Elasticsearch:
    - Host: elasticsearch
    - Port: 9200
    Return: Data yang telah dimuat ke dalam indeks "ecommerce_data" di Elasticsearch.
    '''
    

    df = pd.read_csv(
        "/opt/airflow/dags/cleaned_data.csv"
    )

    es = Elasticsearch("http://elasticsearch:9200")

    if not es.ping():
        raise ConnectionError("Elasticsearch is not reachable")

    actions = [
        {
            "_index": "ecommerce_data",
            "_source": r.to_dict()
        }
        for _, r in df.iterrows()
    ]

    helpers.bulk(es, actions)


default_args = {
    'owner': 'zhafir',
    'start_date': dt.datetime(2024, 11, 1, 9, 0, 0) - timedelta(hours=7),
    "retries": 1,
    'retry_delay': dt.timedelta(minutes=1),
}

with DAG("milestone3_etl",
        default_args=default_args,
        schedule_interval="10,20,30 9 * * 6",
        catchup=False
        ) as dag:
    
    extract = PythonOperator(
        task_id="fetch_from_postgres",
        python_callable=fetch_from_postgres
    )

    transform = PythonOperator(
        task_id="data_cleaning",
        python_callable=data_cleaning
    )

    load = PythonOperator(
        task_id="load_to_elasticsearch",
        python_callable=load_to_elasticsearch
    )

extract >> transform >> load