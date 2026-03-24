import pandas as pd

def load_data(filename="data/movies.csv"):
    df = pd.read_csv(filename)
    df["genre"] = df["genre"].apply(lambda x: set(x.split("|")))
    return df

def recommendation(title, df):
    target = df[df["title"].str.lower() == title.lower()]
    
    if target.empty:
        print("Movie not found")
        return []
    
    target_genres = target.iloc[0]["genre"]
    recommendations = []
    
    for _, row in df.iterrows():
        if row["title"].lower() == title.lower():
            continue
        
        common = target_genres & row["genre"]
        score = len(common)
        
        if score > 0:
            recommendations.append((row["title"], score))
            
    recommendations.sort(key=lambda x: (-x[1], x[0]))    
    return recommendations[:5]

def main():
    df = load_data()
    print("🎬 Movie Recommendation System")
    title = input("Enter movie title:").strip()
    results = recommendation(title, df)
    if not results:
        print("No recommendations found.")
        return
    
    print("\nTop Recommendations:")
    for i, (movie, score) in enumerate(results, start=1):
        print(f"{i}. {movie} ({score} common genres)")

if __name__ == "__main__":
    main()