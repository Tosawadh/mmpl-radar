import matplotlib.pyplot as plt
import numpy as np
import math as m

player = input("Enter PLAYER NAME: ")
nt = float(input("Enter NOTES radar Value: "))
sp = float(input("Enter SPINS radar value: "))
st = float(input("Enter STAMINA radar value: "))
br = float(input("Enter BREAK radar value: "))
tr = float(input("Enter TRICKY radar value: "))
tc = float(input("Enter TECH radar value: "))

categories = ['Notes', 'Spins', 'Stamina', 'Tricky', 'Tech', 'Break']
values = [nt, sp, st, tr, tc, br]

if max(values) == nt:
    c = "pink"
elif max(values) == sp:
    c = "violet"
elif max(values) == st:
    c = "cyan"
elif max(values) == br:
    c = "orange"
elif max(values) == tr:
    c = "yellow"
elif max(values) == tc:
    c = "green"

n = len(categories)
angles = np.linspace(0, 2 * m.pi, n, endpoint=False).tolist()
angles += angles[:1]
values += values[:1]

fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
ax.plot(angles, values, linewidth=2, color=c)
ax.fill(angles, values, color=c, alpha=0.25)

ax.set_theta_offset(m.pi / 2)
ax.set_theta_direction(-1)
ax.set_xticks(angles[:-1])
ax.set_xticklabels([]) # change value to [:-1] to display labels
ax.set_ylim(70, 100) # adjust first value to change minimum value
ax.set_yticks([80, 90]) # adjust ticks in list format ex. [25, 50, 75]
ax.set_yticklabels([])

plt.savefig(f".\\radar\{player}.svg", transparent=True)