# CY-Antibio-Tech project
# Reads the lab data, creates 3 CSV files and 3 graphs.
# Conforms to the Bio-Modelisation course: only tools seen in class
# (variables, branches, lists, split, functions, loops, f-strings, matplotlib).

import math
import matplotlib.pyplot as plt


# ---------------------------------------------------------------------
# 1) Read the file
# ---------------------------------------------------------------------

# Returns the list of rows of the file (each row is a list of strings).
def read_file(path):
    rows = []
    fd = open(path, 'r')
    line = fd.readline()
    while line != '':
        line = line.replace('\n', '')
        line = line.replace('\r', '')
        if line != '':
            row = line.split(';')
            rows.append(row)
        line = fd.readline()
    fd.close()
    # The first row is the header of the CSV file: we remove it.
    rows = rows[1:]
    return rows


# ---------------------------------------------------------------------
# 2) Filter the data
# ---------------------------------------------------------------------

# Keeps the fecal (Colon) measures: mouse, treatment, day, bacteria count.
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


# Keeps the measures of one site (Caecum or Ileum) on the sacrifice day
# (experimental day 0, which is the 21st day of life of the mice).
def get_site(rows, site):
    result = []
    for row in rows:
        if row[8] == site and int(row[5]) == 0:
            treatment = row[2]
            counts = float(row[9])
            result.append([treatment, counts])
    return result


# ---------------------------------------------------------------------
# 3) Write the CSV files
# ---------------------------------------------------------------------

# Writes the fecal data: mouse, treatment, day, bacteria count.
def write_fecal(path, data):
    fd = open(path, 'w')
    fd.write("mouse_ID;treatment;experimental_day;counts_live_bacteria_per_wet_g\n")
    for row in data:
        fd.write(f"{row[0]};{row[1]};{row[2]};{row[3]}\n")
    fd.close()


# Writes the caecum or ileum data: treatment, bacteria count.
def write_site(path, data):
    fd = open(path, 'w')
    fd.write("treatment;counts_live_bacteria_per_wet_g\n")
    for row in data:
        fd.write(f"{row[0]};{row[1]}\n")
    fd.close()


# ---------------------------------------------------------------------
# 4) Calculation functions
# ---------------------------------------------------------------------

# Smallest value of a list.
def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m


# Largest value of a list.
def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m


# Mean of a list.
def mean(values):
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


# ---------------------------------------------------------------------
# 5) Graphs
# ---------------------------------------------------------------------
# We use log10 because the bacteria counts are very different
# (from 100 000 to 100 000 000 000).

# Draws one group (Antibiotic or Placebo):
# colored area between the min and the max, and a mean curve
# of the same color so the legend identifies the group.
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
        # some days have no measure: they are skipped
        if len(values) > 0:
            x.append(day)
            y_min.append(minimum(values))
            y_max.append(maximum(values))
            y_mean.append(mean(values))

    axes.fill_between(x, y_min, y_max, color=color, alpha=0.3, label=treatment)
    axes.plot(x, y_mean, color=color, label=f"{treatment} mean")


# First graph: live bacteria in the feces over the days.
def fecal_graph(data):
    figure, axes = plt.subplots()
    draw_group(axes, data, 'Antibiotic', 'red')
    draw_group(axes, data, 'Placebo', 'blue')
    axes.set_title('Live bacteria in feces (Colon) during the experiment')
    axes.set_xlabel('Experimental day (0 = 21st day of life)')
    axes.set_ylabel('log10(live bacteria / wet g)')
    axes.grid()
    figure.legend(loc='right')
    figure.savefig('images/fecal_graph.png', dpi=300)


# Box plot, used for both the caecum and the ileum.
def box_graph(data, title, image_path):
    placebo = []
    abx = []
    for row in data:
        if row[0] == 'Placebo':
            placebo.append(math.log10(row[1]))
        else:
            abx.append(math.log10(row[1]))

    # horizontal position of the points: 1 for Placebo, 2 for Antibiotic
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
    axes.set_ylabel('log10(live bacteria / wet g)')
    axes.grid()
    figure.legend(loc='right')
    figure.savefig(image_path, dpi=300)


# ---------------------------------------------------------------------
# 6) Main program
# ---------------------------------------------------------------------
# The folders 'input', 'output' and 'images' must exist next to this
# script before running it (create them by hand in the project).

rows = read_file('input/data.csv')

fecal = get_fecal(rows)
write_fecal('output/fecal_data.csv', fecal)
fecal_graph(fecal)

cecal = get_site(rows, 'Caecum')
write_site('output/cecal_data.csv', cecal)
box_graph(cecal, 'Live bacteria in caecum (day 21)', 'images/cecal_graph.png')

ileal = get_site(rows, 'Ileum')
write_site('output/ileal_data.csv', ileal)
box_graph(ileal, 'Live bacteria in ileum (day 21)', 'images/ileal_graph.png')

print('Finished')
