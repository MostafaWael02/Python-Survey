import pandas as pd
import matplotlib.pyplot as plt


# 1. Load Dataset

df = pd.read_csv('C:\\Users\\mosta\\OneDrive\\Desktop\\Elevvo\\Task 4 (Python)\\Survey.csv' , low_memory=False)

# 2. Data Cleaning

# 2.1 Remove Duplicates
df = df.drop_duplicates()

# 2.2 Handle Missing Values 
df = df.dropna(axis=1, thresh=len(df)*0.5)  
df = df.fillna("Unknown")

# 2.3 Standardizing the Column Names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")


# 3. Visual

# 3.1 Visualization
if "q3" in df.columns:
    top_countries = df["q3"].value_counts().head(10)  
    top_countries.plot(kind="bar", color="skyblue", figsize=(8,5))
    plt.title("Top 10 Respondent Countries")
    plt.xlabel("Country")
    plt.ylabel("Number of Respondents")
    plt.xticks(rotation=45)
    plt.show()


# 3.2 Visualization
if "q8" in df.columns:

    df["q8_clean"] = df["q8"].str.strip()

    lang_counts = df["q8_clean"].value_counts()

    top_langs = lang_counts.head(5)
    others = pd.Series({"Other": lang_counts[5:].sum()})
    lang_counts = pd.concat([top_langs, others])
    lang_counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90,
        colors=plt.cm.Paired.colors,
        figsize=(7,7)
    )
    plt.title("Recommended First Programming Language for Aspiring Data Scientists")
    plt.ylabel("")
    plt.show()







