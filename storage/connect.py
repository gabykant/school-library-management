import os
import json

# Fonction pour charger des données à partir d'un fichier JSON
# Le fichier doit exister à l'emplacement spécifié. Sinon, une exception est levée et on quitte le programme.
# Argument 'file_path' : chemin du fichier JSON à charger.
# L'encode est en UTF-8 pour supporter les caractères spéciaux lors des saisies. 
def data_loader(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Le fichier à l'emplacement {file_path} n'existe pas.")
    with open(file_path, 'r', encoding='utf-8') as f:
        if os.path.getsize(file_path) == 0:
            return []
        return json.load(f)
    
# Fonction pour sauvegarder des données dans un fichier JSON
# Argument 'file_path' : chemin du fichier JSON où sauvegarder les données.
# Argument 'data' : données à sauvegarder (doit être sérialisable en JSON).
# json.dump est utilisé pour écrire les données dans le fichier au format JSON.
# L'encode est en UTF-8 pour supporter les caractères spéciaux lors des saisies.
# ensure_ascii=False permet de conserver les caractères spéciaux dans le fichier JSON.
# Indentation de 4 espaces pour une meilleure lisibilité du fichier JSON.
def data_record(file_path, data):
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)