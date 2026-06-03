"""
MONTH 1 - WEEK 1: Colab Environment Setup
CRAI_LAB SIWES Training
Student: Abdulganiyyu Mustapha Muhammad
Date: June 2026
"""

import os
import sys
from datetime import datetime

def setup_colab_environment():
    print("=" * 60)
    print("CRAI_LAB Environment Setup")
    print("=" * 60)
    print(f"\n📌 Python Version: {sys.version}")
    from google.colab import drive
    drive.mount('/content/drive')
    BASE_PATH = '/content/drive/MyDrive/SIWES_CRAI'
    folders = ['week1', 'week2', 'week3', 'week4', 'projects', 'datasets', 'documentation', 'reports', 'logs']
    for folder in folders:
        os.makedirs(f"{BASE_PATH}/{folder}", exist_ok=True)
    return BASE_PATH
