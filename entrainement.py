import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib

# 1. Charger les données équilibrées
df = pd.read_excel("donnees_equilibrees.xlsx")

# 2. Garder uniquement les colonnes numériques utiles (exclure les IP)
features = ["ip.proto", "tcp.srcport", "tcp.dstport", "frame.len"]
X = df[features].fillna(0)
y = df["label"]

# 3. Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# 4. Normalisation
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# 5. Modèles à comparer
modeles = {
    "SVM": SVC(),
    "RandomForest": RandomForestClassifier(random_state=42),
    "KNN": KNeighborsClassifier(),
    "DecisionTree": DecisionTreeClassifier(random_state=42),
}

resultats = {}

for nom, modele in modeles.items():
    modele.fit(X_train_s, y_train)
    pred = modele.predict(X_test_s)
    acc = accuracy_score(y_test, pred)
    resultats[nom] = acc
    print(f"\n===== {nom} =====")
    print(f"Accuracy: {acc:.4f}")
    print(classification_report(y_test, pred))
    print("Matrice de confusion:")
    print(confusion_matrix(y_test, pred))

# 6. Meilleur modèle
meilleur = max(resultats, key=resultats.get)
print(f"\nMeilleur modèle : {meilleur} (accuracy = {resultats[meilleur]:.4f})")

# 7. Sauvegarder le meilleur modèle + scaler
joblib.dump(modeles[meilleur], "model.pkl")
joblib.dump(scaler, "scaler.pkl")
print("Modèle et scaler sauvegardés : model.pkl, scaler.pkl")