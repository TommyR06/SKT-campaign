---
obsidianUIMode: preview
statblock: inline
status: bozza
template: non specificato
---
```zoommap
image: y_Assets/swamp_battle.jpg
# markers is optional; defaults to <image>.markers.json
# markers: y_Assets/Map.jpg.markers.json

# Map view limits
minZoom: 0.005
maxZoom: 8

# Size & interactivity
height: 560px
width: 100%
resizable: true
resizeHandle: native     # left | right | both | native
render: canvas           # or: dom

# Image interpolation: auto | pixelated | crisp-edges
imageRendering: pixelated

# Responsive display (fit into width, no wheel/pinch/dblclick pan/zoom)
responsive: false        # true → always fit; disables pan/zoom gestures

# Storage (optional)
# storage: note          # default is json; use "note" to store markers inline
# id: map-1              # optional stable id for inline storage (per code block)

# Alignment / wrapping (optional)
align: right             # left | center | right
wrap: true               # wrap text; useful with left/right alignment
```


Il party viene circondato da un battaglione di Lizardfolk composto da:
- **1**  [[lizardfolk-sovereign-xmm|Lizardfolk Sovereign]] (CR4)
- **2** [[lizardfolk-subchief-gos|Lizardfolk Subchief]] (CR3)
- **1** [[lizardfolk-render-gos|Lizardfolk Render]] (CR3)
- **3** [[lizardfolk-geomancer-xmm|Lizardfolk Geomancer]] (CR2)
- **3** [[lizardfolk-scaleshield-gos|Lizardfolk Scaleshield]] (CR1)

## Tattica in combattimento

**Scaleshield**: Multiattack + Reaction quando possono
**Geomancer**: [[spike-growth-xphb|Spike Growth]] castato sulla strada (DC 12) per identificarlo. Altro pronto a lanciare Hail of Stone sulla stessa area.In alternativa lanciano due Earth Burst al turno con multiattack.
**Subchief**: Castano Jaws of Semuanya quando riescono, altrimenti [[silence-xphb|Silence]] e [[guiding-bolt-xphb|Guiding Bolt]].
**Render**: Carica in mezzo ai nemici e usa Rend the Field.

Total EXP: 3'600 (600/PC)
Rewards: 
- Pietre preziose (ambra) equivalenti a 400 GP 
- Lizard-Bitterfish crudi equivalenti a 10 razioni da viaggio
- 200 GP in diverso taglio
- Eventualmente scudi spinati
- 3 pozioni ed un olio
**Devono identificarle!**
- 2 [[potion-of-healing-xdmg|Potion of Healing]] 
- 1 [[potion-of-poison-xdmg|Potion of Poison]] (give them 3 Healing Potion if they don't do identify)
- 1 [[oil-of-slipperiness-xdmg|Oil of Slipperiness]]


> [!foldable-monster]- Lizardfolk Sovereign 
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Lizardfolk Sovereign (XMM)
> ```

> [!foldable-monster]- Lizardfolk Geomancer
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Lizardfolk Geomancer (XMM)
> ```


> [!foldable-monster]- Lizardfolk Subchief
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Lizardfolk Subchief (GoS)
> ```

> [!foldable-monster]- Lizardfolk Render
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Lizardfolk Render (GoS)
> ```

> [!foldable-monster]- Lizardfolk Scaleshield
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Lizardfolk Scaleshield (GoS)
> ```

