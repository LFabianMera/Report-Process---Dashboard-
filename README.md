# Mental Health & Social Media Balance Dashboard

This project provides an interactive dashboard and data analysis notebook for exploring the relationship between mental health and social media usage.

## Files
- `dashboard.py`: Streamlit dashboard for visualizing key metrics and relationships in the dataset.
- `socialmedia.ipynb`: Jupyter notebook for data exploration, cleaning, and additional analysis.

## Dataset
- The dashboard and notebook use the dataset: `Mental_Health_and_Social_Media_Balance_Dataset.csv`

## Features
- Interactive filters for age, gender, and social media platform
- Key performance indicators (KPIs) for screen time, sleep quality, stress level, and happiness index
- Visualizations:
  - Screen time vs happiness
  - Stress vs sleep quality
  - Happiness by platform
  - Correlation matrix of numeric metrics
  - Exercise frequency vs happiness
  - Days without social media vs happiness
- Data table of filtered results

## Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the dashboard:
   ```bash
   streamlit run dashboard.py
   ```
3. Open and run the notebook in Jupyter:
   ```bash
   jupyter notebook socialmedia.ipynb
   ```

## Requirements
See `requirements.txt` for all dependencies.

## Author
Fabian
