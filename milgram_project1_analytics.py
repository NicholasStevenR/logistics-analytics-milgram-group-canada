import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1112
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")

chapters = ["Ch.87\nVehicles", "Ch.84\nMachinery", "Ch.85\nElectronics",
            "Ch.73\nSteel Art.", "Ch.40\nRubber", "Ch.39\nPlastics",
            "Ch.62\nWoven App.", "Ch.48\nPaper"]
volumes_m = [3200, 1650, 1100, 880, 640, 420, 280, 200]
mfn_m  = [6.5, 2.5, 5.5, 3.5, 6.5, 6.5, 18.0, 6.0]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

y_pos = np.arange(len(chapters))
bars = ax1.barh(y_pos, volumes_m, color=NAVY, alpha=0.82, height=0.6)
ax1.set_yticks(y_pos); ax1.set_yticklabels(chapters, fontsize=7.5)
ax1.set_xlabel("Annual Shipments", fontsize=8, color=SLATE)
ax1.set_title("Annual Shipment Volume by HS Chapter", fontsize=10, fontweight='bold', color=NAVY)
ax1.grid(axis='x', linestyle='--', alpha=0.4)
for bar, v in zip(bars, volumes_m):
    ax1.text(v+30, bar.get_y()+bar.get_height()/2, str(v), va='center', fontsize=7, color=NAVY)

x = np.arange(len(chapters)); w = 0.32
cusma_m = [0.0]*len(chapters)
ax2.bar(x-w/2, mfn_m, w, label="MFN Rate %", color=AMBER, alpha=0.85)
ax2.bar(x+w/2, cusma_m, w, label="CUSMA Rate %", color=TEAL, alpha=0.85)
ax2.set_xticks(x)
ax2.set_xticklabels([c.split("\n")[0] for c in chapters], fontsize=7.5, rotation=30, ha='right')
ax2.set_ylabel("Duty Rate (%)", fontsize=8, color=SLATE)
ax2.set_title("MFN vs. CUSMA Duty Rate Comparison", fontsize=10, fontweight='bold', color=NAVY)
ax2.legend(fontsize=7); ax2.grid(axis='y', linestyle='--', alpha=0.4)
for i, v in enumerate(mfn_m):
    ax2.text(i-w/2, v+0.2, f"{v}%", ha='center', fontsize=6.5, color=AMBER, fontweight='bold')

plt.suptitle("Milgram Group Canada -- CUSMA Cross-Border Tariff Classification Portfolio", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches='tight'); plt.close()
print(f"Saved: {OUT}")
