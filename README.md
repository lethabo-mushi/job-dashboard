# Data Science Job Market Dashboard

## Overview

This project is an interactive data dashboard that explores trends in the data science job market. The dashboard allows users to analyze job titles, experience levels, and salary trends using a real-world dataset.

The application provides an interactive interface where users can filter job data and visualize key insights about the data science industry. The goal of this project is to demonstrate practical skills in data analysis, data visualization, and building data-driven applications using Python.

## Features

* Interactive dashboard for exploring job market data
* Filter job listings by experience level
* Visualize the most common data science job titles
* Analyze the highest paying data science roles
* View a preview of the dataset used for analysis


## Technologies Used

* Python
* Pandas (data analysis)
* Plotly (interactive data visualization)
* Streamlit (dashboard web application framework)


## Dataset

The dataset used in this project contains information about data science jobs, including:

* Job Title
* Experience Level
* Salary (USD)

The dataset is stored in the file:

jobs.csv


## Project Workflow

### 1. Data Loading

The dataset is loaded using the Pandas library.

### 2. Data Filtering

Users can select an experience level using a sidebar filter. The dataset is then filtered dynamically based on the selected experience level.

### 3. Data Visualization

Interactive visualizations are created using Plotly to show:

* The most common job titles
* The highest paying roles

### 4. Data Exploration

The dashboard also displays a preview of the dataset to allow users to explore the raw data.


## Project Structure

job-dashboard
│
├── app.py
├── jobs.csv
└── README.md


## Installation

1. Clone the repository or download the project files.

2. Install the required Python libraries:

pip install pandas streamlit plotly


## Running the Application

Run the following command in the terminal:

streamlit run app.py

After running the command, a browser window will open automatically displaying the interactive dashboard.


## Example Insights

This dashboard can be used to explore questions such as:

* What are the most common data science job titles?
* Which roles offer the highest salaries?
* How do job trends vary by experience level?


## Future Improvements

* Add filters for country and company location
* Include more advanced visualizations
* Add machine learning models for salary prediction
* Deploy the dashboard online for public access

## Author

Lethabo Mushi
BSc Computer Science Graduate
Aspiring Data Scientist
