import pandas as pd
print("Mission 1: Pandas Series")
scores=[894,1000,893,895,909]
players=pd.Series(scores,index=["Gambit","tdtd_exploder","lerp","Aizo","Dr. Doofenshmirtz"])
print(players)
print("Mission 2: Pandas DataFrame")
data = {
    "Scores": [894, 1000, 893, 895, 909],
    "Players": ["Gambit", "tdtd_exploder", "lerp", "Aizo", "Dr. Doofenshmirtz"],
    "L.O.V.E": ["20","13","1","5","8"],
   "Wins": ["575","1400","576","4","0"]
}
df = pd.DataFrame(data)
print(df)
print("Mission 3: Accesing the Rows")
print(df.loc[0])
print(df.loc[2:3])
print("Mission 4: Reading the CSV Files")
file=pd.read_csv("C:\\Users\\Coolskeleton95\\Desktop\\Python Shennanigans Mark - II\\Space invaders\\Tkinter_5\\Untitled spreadsheet - Sheet1.csv")
print(file.head())
print(file.tail(3))
print(file.info())
print("Mission 5: Cleaning the Data")
print(file.isnull().sum())
cleandata=file.dropna()
print(cleandata)