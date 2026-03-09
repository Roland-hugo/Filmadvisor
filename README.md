# 🎬 FilmAdvisor 🎬

![python](https://img.shields.io/badge/python-3.14-blue)
![postgres](https://img.shields.io/badge/postgres-16-blue)
![poetry](https://img.shields.io/badge/dependency-poetry-blue)
![CLI](https://img.shields.io/badge/interface-CLI-green)
![status](https://img.shields.io/badge/status-stable-success)
![project](https://img.shields.io/badge/project-university-orange)

---

## **Overview**

**FilmAdvisor** is a command-line movie assistant that helps you explore a movie database through **rankings**, **search**, and **advanced filters**. The application can automatically populate its database using **The Movie Database (TMDB)** API, so you always start with a fresh and realistic dataset.

Unlike a simple “top popular / top rated” list, FilmAdvisor is designed to support real decision-making: it lets you compare movies based on objective fields (rating, popularity, runtime, release date, genres), and it provides a structured navigation experience via a clean CLI menu.

FilmAdvisor is a **command-line application (CLI)** built with **Python**, powered by a **PostgreSQL** database, and structured around a **modular runner architecture**.

---

# **✨ Features**

### 🏆 Rankings
- **Top rated** movies (based on `vote_average`)
- **Most popular** movies (based on `popularity`)
- Clean output formatting for quick decision-making

### 🔎 Search
- **Search movies by title** (partial matches supported)
- Display movie details from the database

### 🧰 Advanced Filters
Filter movies by:

- **Genre(s)**
- **Runtime**
- **Release date / period**
- **Minimum rating**
- Combine filters for refined selections

### 🎲 Random Suggestion
Pick a **random movie suggestion** from the database.

### 📊 Analytics & Statistics (planned)
Future analytics may include:

- **Hype vs Quality analysis**
- **Hidden Gems / Hype Traps**
- **Trends by year or decade**
- **Genre reports**
- **ROI / Profitability analysis**

---

# **Getting Started**

## **Prerequisites**

- Python **3.14**
- PostgreSQL **16**
- **Poetry (recommended)** or **pip + venv**
- A **TMDB API key**

---

# **Setup**

### **Step 1 — Clone the repository**

```bash
git clone https://gitlab-mi.univ-reims.fr/el-m0080/projet-sep0803.git
cd projet-sep0803
```

---

### **Step 2 — Create the `.env` file**

Create a `.env` file at the root of the project.

⚠️ **Do NOT commit this file.**

```
API_KEY=your_tmdb_api_key_here
LANGUAGE=en
NB_PAGES=50

DB_HOST=localhost
DB_PORT=5432
DB_NAME=filmadvisor
DB_USER=postgres
DB_PASSWORD=your_password
```

---

# **Installation**

## **Option 1 — Installation with Poetry (recommended)**

### **Step 3 — Install dependencies**

```bash
poetry install
```

### **Step 4 — Launch the application**

```bash
poetry run python -m filmadvisor
```

---

## **Option 2 — Installation with pip + venv**

### **Step 3 — Create a virtual environment**

Windows PowerShell

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### **Step 4 — Install dependencies**

```bash
pip install -r requirements.txt
pip install -e .
```

### **Step 5 — Launch  the application**

```bash
python -m filmadvisor
```

---

# **Running the Project**

### **Method 1 — Run via terminal**

```bash
python -m filmadvisor
```

---

### **Method 2 — Run directly via VS Code**

You can run the program from:

```
src/filmadvisor/__main__.py
```

Steps:

1. Open the file in **VS Code**
2. Click **Run Python File**
3. Run it in the **integrated terminal**

This ensures the CLI works correctly with `input()`.

---

# **CLI Usage**

When you launch the application, the main menu appears:

```
1. Rankings Basic
2. Search movies by title
3. Advanced filters
4. Analyses & statistics
5. Random suggestion
0. Quit
```

Select an option by typing the corresponding number.

---

# **Project Structure**

```
projet-sep0803/
├── src/filmadvisor/
│
│   ├── __main__.py
│   ├── __init__.py
│
│   ├── config/
│   │   ├── constants.py
│   │   └── settings.py
│
│   ├── data_acces/
│   │   ├── utils.py
│   │
│   │   ├── loaders/
│   │   │   └── movies_loaders.py
│   │
│   │   ├── schemas/
│   │   │   └── movies_schemas.py
│   │
│   │   └── tables/
│   │       └── movies_tables.py
│
│   └── runners/
│
│       ├── menu.py
│
│       ├── rankings_basic/
│       │   └── rankings_basic_menu.py
│
│       ├── search_by_title/
│       │   └── movies_search_by_title.py
│
│       ├── filters/
│       │   ├── filters_menu.py
│       │   ├── filters_builder.py
│       │   ├── filters_repository.py
│       │   └── printing.py
│
│       ├── statistical_analytics/
│       │   ├── analytics_menu.py
│       │   ├── analytics_printing.py
│       │   └── analytics_repository.py
│
│       └── random_movie_suggestion/
│           └── random_movie_suggestion.py
│
├── pyproject.toml
├── requirements.txt
├── .pre-commit-config.yaml
└── README.md
```

---

# **Data**

FilmAdvisor stores movies in a PostgreSQL table named **films**.

| Column | Type | Description |
|------|------|------|
| id | int | TMDB movie ID |
| title | text | Movie title |
| release_date | date/text | Release date |
| vote_average | float | Rating score |
| popularity | float | Popularity score |
| budget | int | Movie budget |
| revenue | int | Movie revenue |
| runtime | int | Runtime in minutes |
| genres | text | Genres |

---

# **Variables Description**

| Variable | Description |
|------|------|
| vote_average | Movie quality indicator |
| popularity | Hype indicator |
| runtime | Runtime recommendation |
| genres | Movie category |
| budget, revenue | Used for ROI analytics |

---

# **Authors**

This project was developed as part of the **Management de projets digitaux** course at  
**Université de Reims Champagne-Ardenne (2025-2026).**

Contributors:

- Samuel SIDOLI  
- Manel BENHAMMA  
- Rim EL-MAJIDI-EL-ALAOUI  
- Hugo RONALD  
- Miki PAAGALUA HENRY  

---

# **Notes**

- Never commit `.env`
- Ensure **PostgreSQL is running**
- Provide `.env.example` when sharing the project

---

# **License**

This project is developed for **educational purposes**.

The code may be reused for academic purposes.