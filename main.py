# PROJET Bio Informatique - PréIng 2 BTC
# Lit les donnees du labo, cree 3 figures CSV et 3 graphiques

# On charge 2 bibliotheques :
#  - math : pour math.log10 (logarithme en base 10)
#  - matplotlib.pyplot : pour dessiner. "as plt" = on l'appelle "plt"

import math
import matplotlib.pyplot as plt


# ---------------------------------------------------------------------
# 1) LIRE LE FICHIER
# ---------------------------------------------------------------------

# Renvoie la liste des lignes du fichier (chaque ligne est une liste).

def read_file(path):
    rows = []                       # liste vide, on va la remplir
    fd = open(path, 'r')            # ouvrir le fichier en lecture ('r')
    line = fd.readline()            # on saute la ligne des titres
    while line != '':

        line = fd.readline()        # lire la ligne suivante
        line = line.replace('\n', '')   # enlever le retour a la ligne
        if line != '':
            row = line.split(';')
            rows.append(row)
    fd.close()
    return rows                     # renvoyer la liste


# ---------------------------------------------------------------------
# 2) FILTRER LES DONNEES
# ---------------------------------------------------------------------

# Garde les mesures du Colon : souris, traitement, jour, bacteries.

def get_fecal(rows):
    result = []
    for row in rows:
        if row[8] == 'Colon':
            mouse = row[1]
            treatment = row[2]
            day = int(row[5])
            counts = float(row[9])
            result.append([mouse, treatment, day, counts])
    return result


# Garde les mesures d'un site (Caecum ou Ileum) au jour 0.

def get_site(rows, site):
    result = []
    for row in rows:
        if row[8] == site and int(row[5]) == 0:
            treatment = row[2]
            counts = float(row[9])
            result.append([treatment, counts])
    return result


# ---------------------------------------------------------------------
# 3) ECRIRE LES FICHIERS CSV
# ---------------------------------------------------------------------

def write_fecal(path, data):
    fd = open(path, 'w')
    fd.write("mouse_ID;treatment;experimental_day;counts_live_bacteria_per_wet_g\n")
    for row in data:
        fd.write(f"{row[0]};{row[1]};{row[2]};{row[3]}\n")
    fd.close()


def write_site(path, data):
    fd = open(path, 'w')
    fd.write("treatment;counts_live_bacteria_per_wet_g\n")
    for row in data:
        fd.write(f"{row[0]};{row[1]}\n")
    fd.close()


# ---------------------------------------------------------------------
# 4) FONCTIONS DE CALCUL
# ---------------------------------------------------------------------

# Plus petite valeur d'une liste.
def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m


# Plus grande valeur d'une liste.
def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m


# Moyenne d'une liste.
def mean(values):
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


# ---------------------------------------------------------------------
# 5) LES GRAPHIQUES  (CM 07)
# ---------------------------------------------------------------------

# On utilise log10 car les quantites de bacteries sont tres differentes
# (de 100 000 a 100 000 000 000).

# Dessine un groupe (Antibiotic ou Placebo) :
# zone coloree entre le min et le max, et courbe grise de la moyenne.

def draw_group(axes, data, treatment, color):
    all_days = []
    for row in data:
        all_days.append(row[2])
    first_day = minimum(all_days)
    last_day = maximum(all_days)

    x = []
    y_min = []
    y_max = []
    y_mean = []

    for day in range(first_day, last_day + 1):
        values = []
        for row in data:
            if row[1] == treatment and row[2] == day:
                values.append(math.log10(row[3]))
        # Certains jours n'ont aucune mesure
        if len(values) > 0:
            x.append(day)
            y_min.append(minimum(values))
            y_max.append(maximum(values))
            y_mean.append(mean(values))


    axes.fill_between(x, y_min, y_max, color=color, alpha=0.3, label=treatment)
    axes.plot(x, y_mean, color='gray')


# Premier graphique : bacteries dans les selles au fil des jours.
def fecal_graph(data):
    figure, axes = plt.subplots()
    draw_group(axes, data, 'Antibiotic', 'red')
    draw_group(axes, data, 'Placebo', 'blue')
    axes.set_title('Fecal live bacteria')
    axes.set_xlabel('Washout day')
    axes.set_ylabel('log10(live bacteria/wet g)')
    axes.grid()
    figure.legend(loc='right')
    figure.savefig('images/fecal_graph.png', dpi=300)


# Graphique en boite, utilise pour le caecum et l'ileon.
def box_graph(data, title, image_path):
    placebo = []
    abx = []
    for row in data:
        if row[0] == 'Placebo':
            placebo.append(math.log10(row[1]))
        else:
            abx.append(math.log10(row[1]))

    # position horizontale des points : 1 pour Placebo, 2 pour Antibiotic
    x_placebo = []
    for v in placebo:
        x_placebo.append(1)
    x_abx = []
    for v in abx:
        x_abx.append(2)

    figure, axes = plt.subplots()
    axes.boxplot([placebo, abx])
    axes.scatter(x_placebo, placebo, color='blue', alpha=0.4, label='Placebo')
    axes.scatter(x_abx, abx, color='red', alpha=0.4, label='Antibiotic')
    axes.set_title(title)
    axes.set_xlabel('Treatment (1 = Placebo, 2 = Antibiotic)')
    axes.set_ylabel('log10(live bacteria/wet g)')
    axes.grid()
    figure.legend(loc='right')
    figure.savefig(image_path, dpi=300)


# ---------------------------------------------------------------------
# 6) PROGRAMME PRINCIPAL : c'est ici que tout se lance, dans l'ordre
# ---------------------------------------------------------------------

rows = read_file('input/data.csv')          # lire le fichier du labo

fecal = get_fecal(rows)
write_fecal('output/fecal_data.csv', fecal)
fecal_graph(fecal)                          # dessiner le graphique

cecal = get_site(rows, 'Caecum')            # filtrer pour le caecum
write_site('output/cecal_data.csv', cecal)
box_graph(cecal, 'Cecal live bacteria', 'images/cecal_graph.png')

ileal = get_site(rows, 'Ileum')             # filtrer pour l'ileon
write_site('output/ileal_data.csv', ileal)
box_graph(ileal, 'Ileal live bacteria', 'images/ileal_graph.png')

print('Finished')                           # "Termine"
