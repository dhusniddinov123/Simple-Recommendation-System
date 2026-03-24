# 🎬 Movie Recommendation System (Content-Based)

A Python-based recommendation engine that suggests movies based on genre similarity. This project demonstrates how to build a **Content-Based Filtering** system using set theory and the Pandas library.

## 🧠 How it Works
The system uses **Set Intersection** to calculate a "Similarity Score" between movies. 
1. The user inputs a movie title.
2. The script identifies the genres associated with that movie (e.g., `{Action, Sci-Fi}`).
3. It compares those genres against every other movie in the dataset.
4. The "Score" is the count of overlapping genres.
5. The top 5 highest-scoring movies are returned as recommendations.

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas:** For data manipulation and vectorized calculations.

## 📂 Data Format
The system processes CSV files with the following structure:
| title | genre |
| :--- | :--- |
| Toy Story | Adventure|Animation|Children|Comedy|Fantasy |
| Jumanji | Adventure|Children|Fantasy |

## 📥 How to Run
1. Ensure `movies.csv` is in the `data/` folder.
2. Run the script:
   ```bash
   python main.py