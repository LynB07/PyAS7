import pandas as pd
import matplotlib.pyplot  as PLT
import seaborn as sns

try:
     df=pd.read_csv("openings.csv")
except FileNotFoundError:
    print("Error: File not found!")
    
# printing the first top 5 rows
print(df.head())
# looking at a summary i.e colum datatype
print(df.info())

# checking columns have how many rows with no value
print(df.isnull().sum())
# printing all colums present
print(df.columns)
# removing the unnamed 0 column 
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])
# filling empty move rows with no move to avoid deletion of short games
move_cols = [col for col in df.columns if "move" in col]

df[move_cols] = df[move_cols].fillna("No Move")

print(df.isnull().sum())

# finding mean,count,std among others for num columns
print(df.describe())

grouped=df.groupby("Opening")["Perf Rating"].mean()
print(grouped)
# interesting insight
white_wins=df.groupby("Colour")["White_Wins"].sum()
black_wins=df.groupby("Colour")["Black_Wins"].sum()

print("white wins:",white_wins)
print("black wins:",black_wins )

# data visualization
# line chart of avg perf rating for white vs black

avg_draw = df.groupby("Colour")["Draw %"].mean()

avg_draw.plot(kind="line", marker="o", color="orange")
PLT.title("Average Draw % by Colour")
PLT.xlabel("Colour")
PLT.ylabel("Draw %")
PLT.grid(True)
PLT.show()
# bar chart

# Group by Colour to get the average performance rating
avg_rating = df.groupby("Colour")["Perf Rating"].mean().reset_index()

# Create seaborn bar chart
sns.barplot(x="Colour", y="Perf Rating", data=avg_rating, palette="pastel")


# Simple matplotlib labels
PLT.title("Average Performance Rating by Color")
PLT.xlabel("Color")
PLT.ylabel("Average Rating")

PLT.show()
# histogram
# Histogram of Perf Rating
sns.histplot(df["Perf Rating"], bins=20, kde=True, color="skyblue")

PLT.title("Distribution of Performance Ratings")
PLT.xlabel("Performance Rating")
PLT.ylabel("Frequency")
PLT.show()

# scatter plot
sns.scatterplot(x="Moves", y="Perf Rating", hue="Colour", data=df, alpha=0.6)

PLT.title("Moves vs Performance Rating")
PLT.xlabel("Number of Moves")
PLT.ylabel("Performance Rating")
PLT.legend(title="Colour")
PLT.show()