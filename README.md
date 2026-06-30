# EV Charging Station Expansion Analysis

## Overview

This project analyzes EV charging station distribution across India to identify cities with high business expansion potential. Using Python, Pandas, and Folium, it combines population data with EV charging station locations to calculate an opportunity score and visualize the results on an interactive map.

---

## Objective

* Analyze the distribution of EV charging stations across Indian cities.
* Compare charging infrastructure with city populations.
* Identify cities where expansion opportunities exist.
* Visualize the results on an interactive map.

---

## Technologies Used

* Python
* Pandas
* Folium
* VS Code

---

## Dataset

### EV Charging Stations

Contains charging station details such as:

* Station Name
* State
* City
* Latitude
* Longitude
* Charger Type

### Indian Cities

Contains:

* City
* Latitude
* Longitude
* Population

---

## Project Structure

```
ev-stations-india-expansion/
│
├── data/
│   ├── ev_charging_stations.csv
│   └── indian_cities.csv
│
├── output/
│   ├── recommended_cities.csv
│   └── ev_expansion_map.html
│
├── src/
│   ├── clean_data.py
│   ├── analysis.py
│   └── visualization.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Features

* Data cleaning and preprocessing
* City name normalization
* Population and charging station analysis
* Opportunity score calculation
* Interactive map visualization
* CSV report generation

---

## How to Run

1. Clone the repository

```
git clone <repository-url>
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the project

```
python main.py
```

---

## Output

The project generates:

* `recommended_cities.csv`
* `ev_expansion_map.html`

The HTML file can be opened in any web browser to explore the interactive visualization.

## Project Preview

### Interactive Map

![Map](screenshots/map.png)

### Analysis Results

![CSV](screenshots/results.png)




