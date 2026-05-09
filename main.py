import matplotlib.pyplot as plt
import numpy as np
import math as m
import pandas as pd

print("Select data type")
print("Supported file type")
print("- csv")
print("- json")
print("Type the file type you wish to use")
dataType = input()

if dataType == "csv":
    df = pd.read_csv("values.csv")
elif dataType == "json":
    df = pd.read_json("values.json")
else:
    input("Unsupported file type, press Enter to return")

def genGraph():
    player = df["name"].loc[i]
    a = df["a"].loc[i]
    b = df["b"].loc[i]
    c = df["c"].loc[i]
    d = df["d"].loc[i]
    e = df["e"].loc[i]
    f = df["f"].loc[i]

    categories = ['A', 'B', 'C', 'D', 'E', 'F'] # Change items inside this array to change category name (first item = top, then rotate CW)
    values = [a, b, c, d, e, f]

    n = len(categories)
    angles = np.linspace(0, 2 * m.pi, n, endpoint=False).tolist()
    angles += angles[:1]
    values += values[:1]

    c_fill = "#FBDE00" # Change hex value here to change fill color
    c_line = "#E0E0E0" # Change hex value here to change line color

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.plot(angles, values, linewidth=4, color=c_fill) 
    ax.fill(angles, values, color=c_fill, alpha=0.25)

    ax.set_theta_offset(m.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories) # show: (categories) / hide: ([])
    ax.set_ylim(0, 100) # adjust first value to change minimum value
    ax.set_yticks([20, 40, 60, 80]) # adjust ticks in list format ex. [25, 50, 75]
    ax.set_yticklabels([])
    ax.grid(True, color=c_line)
    ax.spines["polar"].set_color(c_line)

    for spine in ax.spines.values():
        spine.set_linewidth(2)
        spine.set_edgecolor(c_line)

    plt.savefig(f".\\radar\\{player}.png", transparent=False) # Change value to False if you don't want transparent background

try:
    print("Please wait...")
    for i in range (len(df)):
        genGraph()
    input(f"Successfully generated total of {i + 1} radar(s), press Enter to return")
except:
    print("Incorrect data values, press Enter to return")