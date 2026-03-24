# 🎬 Movie Recommendation System (Content-Based)

A Python-based recommendation engine that suggests movies based on genre similarity. This project demonstrates how to build a **Content-Based Filtering** system using set theory and the Pandas library.

## 🧠 How it Works
The system uses **Set Intersection** to calculate a "Similarity Score" between movies. 

**Example:**
- **User likes:** *Inception* (`Sci-Fi`, `Action`, `Thriller`)
- **System finds:** *John Wick* (`Action`, `Thriller`)
- **Similarity Score:** 2 (Common genres: `Action` and `Thriller`)

The script compares your chosen movie against every other movie in the dataset and returns the top 5 highest-scoring matches.

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas:** Used for data manipulation and vectorized calculations.

## 📂 Data Format
The system processes CSV files structured with an ID, Title, and Pipe-separated (`|`) Genres:

| id | title | genre |
| :--- | :--- | :--- |
| 1 | Inception | Sci-Fi\|Action\|Thriller |
| 2 | Interstellar | Sci-Fi\|Drama |
| 4 | Avengers | Action\|Sci-Fi |

## 📥 How to Run
1. Ensure your `movies.csv` is inside a folder named `data/`.
2. Run the script:
   ```bash
   python main.py

---

Part of my **ML Internship Journey** - Focusing on Recommendation Systems and Data Structures.