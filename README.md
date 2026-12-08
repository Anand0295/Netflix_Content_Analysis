# Netflix Content Analysis

## About Dataset

The **Netflix Movies and TV Shows** dataset (`netflix_titles.csv`) contains **8,807 titles** available on Netflix, including movies and TV shows along with director, cast, country, date added, release year, rating, duration, and genre listings (`listed_in`).

Real-world catalog tables are messy: dates appear with leading whitespace, durations mix minutes (`90 min`) and seasons (`2 Seasons`), and thousands of rows have missing directors or countries. Cleaning and reshaping this table reveals how Netflix expanded globally and shifted its catalog over the years.

## Dataset Features

- **show_id:** Unique catalog identifier.
- **type:** `Movie` or `TV Show`.
- **title:** Title of the movie or series.
- **director / cast:** Director(s) and cast members.
- **country:** Country or comma-separated countries of production.
- **date_added:** Date added to Netflix.
- **release_year:** Original release year.
- **rating:** Age/content maturity rating.
- **duration:** Runtime in minutes (Movies) or seasons (TV Shows).
- **listed_in:** Comma-separated genres.
- **description:** Brief synopsis.

## Potential Applications

- Exploratory Data Analysis & Storytelling
- Real-World Messy Date & String Cleaning
- Multi-Label Genre and Country Explosion Analysis
- Streaming Content Trend Visualization
- Interactive Catalog Dashboards with Streamlit

## Learning Objectives

- Clean inconsistent `date_added` strings and extract addition years.
- Parse mixed `duration` strings into separate numeric `duration_minutes` and `duration_seasons` columns.
- Handle missing `director`, `cast`, and `country` values transparently.
- Plot catalog growth by year, country, and genre.

## Dataset Characteristics

- Number of Records: **8,807**
- Number of Features: **12**
- File Format: **CSV**
- Data Type: Structured & Semi-Structured Text Data
- Domain: Media and Entertainment Analytics

This dataset is ideal for learners practicing messy data cleaning and visual storytelling in Python.

## Live App

[Netflix Content Analysis (Streamlit)](https://netflixcontentanalysis-bxazyje8qjwu6hdwpixw5m.streamlit.app)
