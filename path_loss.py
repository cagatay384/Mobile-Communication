import numpy as np
import matplotlib.pyplot as plt

# mobile unit/antenna height (in meters)
hm = 1.5
# base station height (in meters)
hb = 30
# frequencies to compare (in MHz)
freq = [450, 900, 1800, 1950]
# range starts from: 1 ends in: 8 km, step size: 0.3 km
d = np.append(np.arange(1, 8, 0.3), 8)


# mobile antenna correction factor a(hm) for a large city
# both models use the same a(hm), so we write it once
def a_hm(f, hm):
    if f <= 200:
        return 8.29 * (np.log10(1.54 * hm) ** 2) - 1.1
    else:
        return 3.2 * (np.log10(11.75 * hm) ** 2) - 4.97


# Okumura-Hata: valid for 150-1500 MHz
def pl_okumura_hata(d, f, hb, hm):
    return (69.55 + 26.16 * np.log10(f) - 13.82 * np.log10(hb) - a_hm(f, hm)
            + (44.9 - 6.55 * np.log10(hb)) * np.log10(d))


# COST 231-Hata: valid for 1500-2000 MHz
# we set cm as 3 because we work in a metropolitan area
def pl_cost231_hata(d, f, hb, hm, cm=3):
    return (46.3 + 33.9 * np.log10(f) - 13.82 * np.log10(hb) - a_hm(f, hm)
            + (44.9 - 6.55 * np.log10(hb)) * np.log10(d) + cm)


# plotting the graphs
fig, ax = plt.subplots(figsize=(9, 5))

for f in freq:
    if 1500 <= f <= 2000:
        pl = pl_cost231_hata(d, f, hb, hm, cm=3)
        label = f"{f} MHz (COST 231-Hata)"
    elif 150 <= f < 1500:
        pl = pl_okumura_hata(d, f, hb, hm)
        label = f"{f} MHz (Okumura-Hata)"
    else:
        print(f"{f} MHz is outside both models, skipped")
        continue

    ax.plot(d, pl, marker="o", markersize=3, label=label)

ax.set_title(f"Urban Path Loss vs. Distance (Large City, $C_m$ = 3 dB, "
             f"hb = {hb} m, hm = {hm} m)")
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Path Loss (dB)")
ax.grid(True, alpha=0.3)
ax.legend(title="Frequency & Model")

plt.tight_layout()
plt.savefig("/Users/cagatayonbasioglu/Desktop/path_loss.pdf", bbox_inches="tight")
plt.savefig("/Users/cagatayonbasioglu/Desktop/path_loss.png", dpi=300, bbox_inches="tight")
plt.show()
