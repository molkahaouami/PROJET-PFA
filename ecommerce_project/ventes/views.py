import pandas as pd
import os
from django.conf import settings
from django.shortcuts import render

def liste_ventes(request):
    chemin = os.path.join(settings.BASE_DIR, "ventes.csv")
    df = pd.read_csv(chemin)

    data = df.to_dict(orient="records")

    return render(request, "ventes/liste.html", {"data": data})