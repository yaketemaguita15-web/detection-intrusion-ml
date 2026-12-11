import pandas as pd

df = pd.read_csv("donnees.csv", on_bad_lines="skip", engine="python")
def label(row):
    if row["ip.src"] == "192.168.88.129" or row["ip.dst"] == "192.168.88.129":
        return 1
    elif row["ip.src"] == "192.168.88.130" or row["ip.dst"] == "192.168.88.130":
        return 0
    else:
        return None

df["label"] = df.apply(label, axis=1)
df = df.dropna(subset=["label"])
df["label"] = df["label"].astype(int)

print(df["label"].value_counts())
from sklearn.utils import resample

df_0 = df[df["label"] == 0]
df_1 = df[df["label"] == 1]

df_0_bal = resample(df_0, n_samples=len(df_1), random_state=42)
df_bal = pd.concat([df_0_bal, df_1]).sample(frac=1, random_state=42).reset_index(drop=True)

df_bal.to_excel("donnees_equilibrees.xlsx", index=False)
print("Fichier équilibré :", df_bal["label"].value_counts())

df.to_excel("donnees_etiquetees.xlsx", index=False)
print("Fichier Excel créé : donnees_etiquetees.xlsx")

