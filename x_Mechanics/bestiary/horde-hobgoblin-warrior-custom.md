---
obsidianUIMode: preview
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Hoard of Hobgolin Warrior (Custom)"
---

# Hoard of Hobgolin Warrior (Custom)
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Rules for the horde:
- **Area damage:** The Horde takes damage normally. An AoE spell can potentially eliminate multiple members.
- **Single-target attacks:** Damage is applied to the shared HP pool.
- **Conditions:** Conditions affecting the whole Horde affect all its members. Effects that would incapacitate a single creature should not automatically incapacitate all four.

Compact line of **4** [[hobgoblin-warrior-xmm|Hobgoblin Warrior]]. They all attack together and the lower the HP are, the less powerful it gets.

| HP    | Survivors | Advantage Hit Melee | Damage Melee | Damage Ranged |
| ----- | --------- | ------------------- | ------------ | ------------- |
| 44-59 | 4         | Yes                 | 44           | 20            |
| 29-43 | 3         | Yes                 | 33           | 15            |
| 14-28 | 2         | Yes                 | 22           | 10            |
| 0-14  | 1         | **No**                  | 11           | 5             |



```statblock
"name": "Hoard of Hobgolin Warrior (Custom)"
"size": "Medium"
"type": "fey"
"subtype": "goblinoid"
"alignment": "Lawful Evil"
"ac": !!int "18"
"hp": !!int "59"
"hit_dice": "14d6 + 2"
"modifier": !!int "3"
"stats":
  - !!int "13"
  - !!int "12"
  - !!int "12"
  - !!int "10"
  - !!int "10"
  - !!int "9"
"speed": "30 ft."
"gear":
  - "[half plate armor](x_Mechanics/CLI/items/half-plate-armor-xphb.md)"
  - "[longbow](x_Mechanics/CLI/items/longbow-xphb.md)"
  - "[longsword](x_Mechanics/CLI/items/longsword-xphb.md)"
  - "[shield](x_Mechanics/CLI/items/shield-xphb.md)"
"senses": "[Darkvision](x_Mechanics/CLI/rules/senses.md#Darkvision) 60 ft., passive\
  \ Perception 10"
"languages": "Common, Goblin"
"cr": "4"
"traits":
  - "desc": "The hobgoblin has [Advantage](x_Mechanics/CLI/rules/variant-rules/advantage-xphb.md)\
      \ on an attack roll against a creature if at least one of the hobgoblin's allies\
      \ is within 5 feet of the creature and the ally doesn't have the [Incapacitated](x_Mechanics/CLI/rules/conditions.md#Incapacitated)\
      \ condition."
    "name": "Pack Tactics"
  - "desc": "The Horde consists of four Creatures sharing a single HP pool. Its offensive capabilities decrease as its members are killed, as described in Horde Strength below."
    "name": "Horde Formation"
"actions":
  - "desc": "*Melee Attack Roll:* +3 (Advantage if more than 1 survivor), reach 5 ft. *Hit:* 44-33-22-11 (2d10 + 1 per surviving warrior) Slashing damage."
    "name": "Horde Assault"
  - "desc": "*Ranged Attack Roll:* +3, range 150/600 ft. *Hit:* 20-15-10-5 (1d8 + 1 per surviving warrior) Piercing damage plus DC 12 CON ST for high dosage of poison, failure takes 14 (6d4) Poison damage, success half."
    "name": "Longbow Volley"
"source":
  - "XMM"
"image": "x_Mechanics/CLI/bestiary/fey/token/hobgoblin-warrior-xmm.webp"
```
^statblock

