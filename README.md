\# Détection d'intrusion réseau — ML + Flask



Projet de classification du trafic réseau (normal vs attaque) basé sur une capture Wireshark, avec déploiement via une API Flask.



\## Contexte



\- 3 machines virtuelles sur le même réseau (serveur web, client, attaquant Kali)

\- Capture de \~89 000 paquets avec Wireshark/tshark

\- Étiquetage par IP source/destination (Kali = attaque, client = normal)

\- Équilibrage des classes (15 093 lignes par classe)

\- Entraînement et comparaison de 4 modèles : SVM, Random Forest, KNN, Decision Tree

\- Déploiement du meilleur modèle (Random Forest, accuracy ≈ 99,8%) via une API Flask



\## Fichiers



\- `app.py` : API Flask de prédiction

\- `model.pkl` : modèle Random Forest entraîné

\- `scaler.pkl` : normaliseur (StandardScaler)

\- `entrainement.py` : script d'entraînement et comparaison des modèles

\- `etiquetage.py` : script d'étiquetage des données brutes

\- `requirements.txt` : dépendances Python



\## Installation



```bash

pip install -r requirements.txt

```



\## Lancer l'API



```bash

python app.py

```



L'API écoute sur `http://localhost:5000`.



\## Utilisation



Requête POST sur `/predict` :



```bash

curl -X POST http://localhost:5000/predict \\

&#x20; -H "Content-Type: application/json" \\

&#x20; -d '{"ip\_proto": 6, "tcp\_srcport": 45495, "tcp\_dstport": 80, "frame\_len": 1514}'

```



Réponse :

```json

{"prediction": 1, "label": "Attaque"}

```



\## Résultats des modèles



| Modèle         | Accuracy |

|----------------|----------|

| SVM            | 80.1%    |

| Random Forest  | 99.8%    |

| KNN            | 98.8%    |

| Decision Tree  | 99.8%    |

