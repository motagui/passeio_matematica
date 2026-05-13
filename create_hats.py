import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(10, 5))

# Desenhar parede
wall = patches.Rectangle((-0.2, -1), 0.4, 6, facecolor='gray', edgecolor='black', hatch='\\\\\\')
ax.add_patch(wall)

def draw_person(x, y, label, hat_color):
    # Cabeça
    head = patches.Circle((x, y), 0.4, facecolor='white', edgecolor='black', lw=2)
    ax.add_patch(head)
    
    # Tronco
    ax.plot([x, x], [y-0.4, y-2], color='black', lw=2)
    
    # Braços
    ax.plot([x-0.4, x+0.4], [y-1, y-1], color='black', lw=2)
    
    # Pernas
    ax.plot([x, x-0.4], [y-2, y-3], color='black', lw=2)
    ax.plot([x, x+0.4], [y-2, y-3], color='black', lw=2)
    
    # Chapéu
    hat = patches.Polygon([[x-0.5, y+0.3], [x+0.5, y+0.3], [x, y+1.2]], facecolor=hat_color, edgecolor='black', lw=2)
    ax.add_patch(hat)
    
    # Rótulo
    ax.text(x, y-3.8, label, fontsize=20, fontweight='bold', ha='center')

# Prisioneiros
draw_person(-6, 3, 'A', 'blue')
draw_person(-4, 3, 'B', 'red')
draw_person(-2, 3, 'C', 'blue')
draw_person(2, 3, 'D', 'red')

# Setas de visão
ax.annotate('', xy=(-4.5, 3), xytext=(-5.5, 3), arrowprops=dict(arrowstyle="->", color='black', ls='--', lw=1.5))
ax.annotate('', xy=(-2.5, 3), xytext=(-3.5, 3), arrowprops=dict(arrowstyle="->", color='black', ls='--', lw=1.5))
ax.plot([-5.5, -2.5], [3.3, 3.3], color='black', ls='--', lw=1.5)
ax.annotate('', xy=(-2.5, 3.3), xytext=(-2.6, 3.3), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))

ax.set_xlim(-8, 4)
ax.set_ylim(-2, 6)
ax.axis('off')

plt.tight_layout()

# Salvar como chapéus.png e chapeu.png
plt.savefig('chapéus.png', dpi=300, bbox_inches='tight')
plt.savefig('chapeu.png', dpi=300, bbox_inches='tight')

print("Imagens criadas com sucesso.")
