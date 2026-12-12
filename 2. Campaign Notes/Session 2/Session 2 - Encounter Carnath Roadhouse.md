---
obsidianUIMode: preview
statblock: inline
status: bozza
template: non specificato
---
> [!note]- Carnath Roadhouse - Downstairs
>```zoommap
>image: y_Assets/Carnath Roadhouse - Downstairs.jpg
># markers is optional; defaults to <image>.markers.json
># markers: Assets/Map.jpg.markers.json
>
># Map view limits
>minZoom: 0.005
>maxZoom: 8
>
># Size & interactivity
>height: 560px
>width: 100%
>resizable: true
>resizeHandle: native     # left | right | both | native
>render: canvas           # or: dom
>
># Image interpolation: auto | pixelated | crisp-edges
>imageRendering: pixelated
>
># Responsive display (fit into width, no wheel/pinch/dblclick pan/zoom)
>responsive: false        # true → always fit; disables pan/zoom gestures
>
># Storage (optional)
># storage: note          # default is json; use "note" to store markers inline
># id: map-1              # optional stable id for inline storage (per code block)
>
># Alignment / wrapping (optional)
>align: right             # left | center | right
>wrap: true               # wrap text; useful with left/right alignment
>```

> [!note]- Carnath Roadhouse - Upstairs
>```zoommap
>image: y_Assets/Carnath Roadhouse - Upstairs.jpg
># markers is optional; defaults to <image>.markers.json
># markers: Assets/Map.jpg.markers.json
>
># Map view limits
>minZoom: 0.005
>maxZoom: 8
>
># Size & interactivity
>height: 560px
>width: 100%
>resizable: true
>resizeHandle: native     # left | right | both | native
>render: canvas           # or: dom
>
># Image interpolation: auto | pixelated | crisp-edges
>imageRendering: pixelated
>
># Responsive display (fit into width, no wheel/pinch/dblclick pan/zoom)
>responsive: false        # true → always fit; disables pan/zoom gestures
>
># Storage (optional)
># storage: note          # default is json; use "note" to store markers inline
># id: map-1              # optional stable id for inline storage (per code block)
>
># Alignment / wrapping (optional)
>align: right             # left | center | right
>wrap: true               # wrap text; useful with left/right alignment
>```


> [!session-events] Event
>  Combattimento interrotto con una orda di hobgoblin morta, warlord mezza vita, ogre caduto e con [[tashas-hideous-laughter-xphb|Tasha's Hideous Laughter]] from [[Krieg Zamok]] e orda di goblin caduti da platform.


Il raid sotto il controllo di Chief Guh. Attacca [[Carnath Roadhouse]] per cercare cibo.
 - **1** [[hobgoblin-warlord-xmm|Hobgoblin Warlord]] (CR6)
 - **2** [[horde-hobgoblin-warrior-custom|Hoard of Hobgolin Warrior (Custom)]] (CR 4)
- **1** [[ogre-hunker-huge-custom|Ogre Hunker Huge (Custom)]] (CR5) 
- **1** [[horde-goblin-warrior-custom|Horde Goblin Warrior (Custom)]] (CR1)
- **2** [[goblin-boss-xmm|Goblin Boss (Assassin)]] (CR1)

Con i PCs ci sono anche:
- [[Ardred Briferhew]], comandante delle guardie, [[warrior-veteran-xmm|Warrior Veteran]]
- **1** [[horde-guard-custom|Horde Guard (Custom)]]

> [!note]- Encounter Image
> [[Carnath Roadhouse Encounter.png]]


## Tattica in combattimento

Before: Vedetta nota dei movimenti, animali si agitano. Hobgoblin uccidono la vedetta con arco ed entrano da ingresso aperto da Goblin Assassini.
1. Orda A di hobgoblins portano dentro il carro a tutta velocità contro muro di magazzino, Warlord us scroll [[shatter-xphb|Shatter]] contro muro, seconda Orda B lancia 4 [[alchemists-fire-xphb|Alchemist's Fire]] contro il piano terra della locanda.
	1. Qualcuno resta intrappolato con porta a fuoco (non guardie!)
2. Orda A entra da buco con asce e si precipita a saccheggiare (escono sempre assieme a turni alterni per scaricare merce, dopo 4 turni portano via carro), Orda B si raduna attorno a Warlord e corrono in Melee contro Guardie (cosi da rendere difficile AOE). Warlord usa Parry contro prima attacco su Orda B per farlo missare. Il tetto della stalla al centro crolla.
3. Ogre sfonda porta della stalla ed entra nel cortile interno. Orda C (Goblin) fanno fuoco su chiunque vedono dei PC come principale minaccia (hanno +5 AC da platform).
4. Ogre si avvicina a Warlord per ricevere Aura of Authority. Si sentono urla, i Goblin Assassini hanno accoltellato 2  NPCs (uno sopra ed uno vicino alle stalle), paralizzato, e lo vogliono trascinare via. Orda A esce a scaricare carico.


### Quick Notes
Iniziativa: Assassini (19), Warlord (17), Orda A-B (15), Ogre (8), Orda C (12),  Guardie (10), Ardred (14), 

Hit roll: Assassini (+4), Warlord (+6), Orda A-B (+3), Ogre (+8), Orda C (+4), Guardi (+2), Ardred (+5)

Damage: Assassini (1d6+2x2), Warlord (2d6+4x3), Orda A-B (44-33-22-11), Ogre (3d8+5x2), Orda C (20-15-10-5), Guardi (16-12-8-4), Ardred (2d6+3x2)

 - [[hobgoblin-warlord-xmm|Hobgoblin Warlord]]:  **3 Multiattacks**, Parry as Reaction for nearby hobgoblin, Aura of Authority (Adv to allies)
- [[horde-hobgoblin-warrior-custom|Hoard of Hobgolin Warrior (Custom)]]: Adv  su Melee finché ce ne sono almeno due!
- [[ogre-hunker-huge-custom|Ogre Hunker Huge (Custom)]]: **2 Multiattacks**, Creature colpite in Melee si beccano [Prone](x_Mechanics/CLI/rules/conditions.md#Prone).
-  When Ogre sotto 35 HP usa **Desperate Stampede**


> [!note]- Desperate Stampede
>**Desperate Stampede**
>The giant moves up to 40 feet in a straight line without provoking Opportunity Attacks. It can move through the spaces of Large or smaller creatures during this movement.
>Each creature in a 10-foot-wide line along its path must make a **DC 16 Dexterity saving throw**.
>- **Failure:** 22 (4d8 + 4) Bludgeoning damage and the Prone condition.
>- **Success:** Half damage and no Prone condition.
>The giant must end its movement in an unoccupied space. This action replaces its Multiattack for that turn.

Total EXP: **6.900 XP**
Rewards:

Coins and valuables 450 GP
Recovered trade goods 500 GP
Potion of Greater Healing 150 GP
2 × Alchemist's Fire 100 GP
Warlord's magic item 

- 450 GP in diverso taglio
- Spezie rare ed insaccati : 150 GP.
- Vino e liquori di varia qualità: 300 GP
- 2 barili di [[Lizard-Bitterfish]] sotto sale: 100 GP.
- Beni vari, tessuti ed attrezzi da cucina: 150 GP
- 2 [[alchemists-fire-xphb|Alchemist's Fire]]: 100 GP
- [[stone-of-good-luck-xdmg|Stone of Good Luck]]
- Foglio in Goblinoid, DC 12 INT per capire che é lista con alcuni elementi spuntati, infondo c'é **HAUG RUNE**
- Mappa 
- **A list of food quantities, written in Goblin, with references to an enormous appetite and a growing demand for supplies. It mentions Guh by name.**
- **Haug Rune**

> [!foldable-monster]- Hobgoblin Warlord (XMM)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Hobgoblin Warlord (XMM)
> ```

> [!foldable-monster]- Hoard of Hobgolin Warrior (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Hoard of Hobgolin Warrior (Custom)
> ```


> [!foldable-monster]- Ogre Hunker Huge (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Ogre Hunker Huge (Custom)
> ```

> [!foldable-monster]- Horde Goblin Warrior (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Horde Goblin Warrior (Custom)
> ```


> [!foldable-monster]- Goblin Boss (XMM)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Goblin Boss (XMM)
> ```

