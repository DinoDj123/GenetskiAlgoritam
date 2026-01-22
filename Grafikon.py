import matplotlib.pyplot as plt
import numpy as np

# Generacija 1 | Najbolji fitnes: 0.9614
# Generacija 2 | Najbolji fitnes: 0.9631
# Generacija 3 | Najbolji fitnes: 0.9631
# Generacija 4 | Najbolji fitnes: 0.9631
# Generacija 5 | Najbolji fitnes: 0.9631
# Generacija 6 | Najbolji fitnes: 0.9631
# Generacija 7 | Najbolji fitnes: 0.9631
# Generacija 8 | Najbolji fitnes: 0.9631
# Generacija 9 | Najbolji fitnes: 0.9631
# Generacija 10 | Najbolji fitnes: 0.9631
# Generacija 11 | Najbolji fitnes: 0.9631
# Generacija 12 | Najbolji fitnes: 0.9631
# Generacija 13 | Najbolji fitnes: 0.9631
# Generacija 14 | Najbolji fitnes: 0.9631
# Generacija 15 | Najbolji fitnes: 0.9631
# Generacija 16 | Najbolji fitnes: 0.9649
# Generacija 17 | Najbolji fitnes: 0.9649
# Generacija 18 | Najbolji fitnes: 0.9649
# Generacija 19 | Najbolji fitnes: 0.9649
# Generacija 20 | Najbolji fitnes: 0.9649
# Generacija 21 | Najbolji fitnes: 0.9649
# Generacija 22 | Najbolji fitnes: 0.9649
# Generacija 23 | Najbolji fitnes: 0.9649
# Generacija 24 | Najbolji fitnes: 0.9649
# Generacija 25 | Najbolji fitnes: 0.9649
#
# Najbolji pronađeni hiperparametri:
# Broj stabala: 110
# Maksimalna dubina: 14
# Min uzoraka u listu: 3
# Najbolja tačnost: 0.9649

generacije = list(range(1, 26))
fitnes = [
    0.9614, 0.9631, 0.9631, 0.9631, 0.9631, 0.9631, 0.9631, 0.9631, 0.9631, 0.9631,
    0.9631, 0.9631, 0.9631, 0.9631, 0.9631, 0.9649, 0.9649, 0.9649, 0.9649, 0.9649,
    0.9649, 0.9649, 0.9649, 0.9649, 0.9649
]

plt.figure(figsize=(12, 7))
plt.plot(generacije, fitnes, marker='o', linewidth=2.5, markersize=6, color='#2E86AB')

plt.xlabel('Generacija', fontsize=12)
plt.ylabel('Najbolji fitnes (accuracy)', fontsize=12)
plt.title('Evolucija najboljeg fitnesa - plateau linije', fontsize=14, fontweight='bold')

plt.grid(True, alpha=0.4)
plt.xticks(range(1, 26, 1))
plt.yticks(np.arange(0.9610, 0.9655, 0.0002))
plt.ylim(0.9610, 0.9655)


plt.annotate('0.9614', (1, 0.9614), xytext=(0, 12), textcoords='offset points',
             fontsize=10, ha='center', fontweight='bold', color='blue')
plt.annotate('0.9631', (2, 0.9631), xytext=(0, 12), textcoords='offset points',
             fontsize=10, ha='center', fontweight='bold', color='orange')
plt.annotate('0.9649', (16, 0.9649), xytext=(0, 18), textcoords='offset points',
             fontsize=10, ha='center', fontweight='bold', color='green')

plt.tight_layout()
plt.savefig('fitness_plateau.png', dpi=300, bbox_inches='tight')
plt.show()