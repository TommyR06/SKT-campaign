---
status: bozza
template: non specificato
---


> [!note]- Carnath Roadhouse - Downstairs
>```zoommap
>image: y_Assets/High Road Encounter.jpeg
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


## Caduta in [[Mare della Spada]]

Distanza:  **6m** sopra ad acque profonde e turbolenti.

**In caso di caduta:**

1. 2d6 bludgeoning damage.
2. Reaction to make a DC 15 Strength (Athletics) or Dexterity (Acrobatics) check to halve the falling damage.
3. They land in the water and have the [Prone](x_Mechanics/CLI/rules/conditions.md#Prone)  condition if they take damage (*Spendono metá del prossimo movimento per rimettersi in equilibrio*).
4. They remain in initiative and can swim to a nearby rocky shelf or rope ladder.

The water is deep enough to prevent them from striking the bottom.


## Monsters

> [!quote] Frost Giant
> Il piccoletto é nostro! Gli altri possono essere lasciati al mare!

Il banda sotto gli ordini del giovane capitano [[frost-giant-young-custom|Young Frost Giant]] **Decksworn**, che ha ricevuto in incarico da [[jarl-storvald-skt|Jarl Storvald]] ti rapire [[Ostra Thistleflame]] per sfruttare la conoscenza dell'halfling nelle rotte marittime.

- **1** [[frost-giant-young-custom|Young Frost Giant]] (CR6)
- **3** [[winter-wolf-xmm|Winter Wolf]] (CR3)
- **1** [[horde-rimehook-rider-custom|Horde of Rimehook Riders]] (CR3)
- **1** [[rimehook-rider-custom|Rimehook Rider]] (CR2)


## Tattica in combattimento



### Quick Notes
Iniziativa:  Wolfes (17), Rimehook Orda (15), Giant (10), Rimehook (8)

Hit roll: Wolfes (+6), Rimehook Orda (+4), Giant (+7), Rimehook (+4)

Damage: Wolfes (2d6 + 4), Rimehook Orda (20-15-10-5), Giant (10poierc+4cold), Rimehook (5)


- [[winter-wolf-xmm|Winter Wolf]]: Hitted creature is Prone.
- [[horde-rimehook-rider-custom|Horde of Rimehook Riders]]: Move creature on hit
- [[frost-giant-young-custom|Young Frost Giant]]: DC 14 STR/DEX saving throw (target's choice) or be pushed 5 feet in a direction chosen by the giant.
- [[rimehook-rider-custom|Rimehook Rider]]: Move creature on hit

Total EXP:


Rewards:
- Mixed gold and silver coins: 120 GP
- Three carved whalebone trade tokens: 75 GP
- Pale-blue sapphire taken from a merchant ship: 75 GP
- Miscellaneous jewellery and silver ornaments: 30 GP
- 1 × **Potion of Resistance (Cold).**
- Nota in Giant:
> To the captain of the eastern raiding party.
> The navigator must be brought to Svardborg alive. His knowledge of the northern currents and hidden passages is essential.
> Do not destroy his charts. Do not allow them to fall into the hands of the small folk.
> The Jarl will reward those who succeed. Those who fail will answer to him personally.


> [!foldable-monster]- Young Frost Giant (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Young Frost Giant (Custom)
> ```

> [!foldable-monster]- Winter Wolf (XMM)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Winter Wolf (XMM)
> ```

> [!foldable-monster]- Horde of Rimehook Riders (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Horde of Rimehook Riders (Custom)
> ```

> [!foldable-monster]- Rimehook Rider (Custom)
> ```statblock
> layout: Basic 5e Layout Copy
> monster: Rimehook Rider (Custom)
> ```
