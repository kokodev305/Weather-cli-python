import json
import urllib.request

villes = {
    "alger": (36.75, 3.06),
    "oran": (35.70, -0.63),
    "constantine": (36.37, 6.61),
    "annaba": (36.90, 7.77),
    "tamanrasset": (22.79, 5.53),
    "bechar": (31.62, -2.22)
}


def meteo(lat, lon):
    url = ("https://api.open-meteo.com/v1/forecast?latitude=" + str(lat)
           + "&longitude=" + str(lon) + "&current_weather=true")
    reponse = urllib.request.urlopen(url)
    donnees = json.loads(reponse.read().decode("utf-8"))
    return donnees["current_weather"]


while True:
    nom = input("Ville (ou q pour quitter) : ").strip().lower()

    if nom == "q":
        break

    if nom in villes:
        lat, lon = villes[nom]
        try:
            m = meteo(lat, lon)
            print(nom, ":", m["temperature"], "°C, vent", m["windspeed"], "km/h")
        except Exception as e:
            print("Erreur :", e)
    else:
        print("Ville inconnue. Choix :", list(villes.keys()))

print("Au revoir !")
