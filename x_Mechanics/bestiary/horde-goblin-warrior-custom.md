---
obsidianUIMode: preview
statblock: inline
statblock-link: "#^statblock"
aliases:
  - Horde Goblin Warrior (Custom)
---

# Horde Goblin Warrior (Custom)
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Rules for the horde:
- **Area damage:** The Horde takes damage normally. An AoE spell can potentially eliminate multiple members.
- **Single-target attacks:** Damage is applied to the shared HP pool.
- **Conditions:** Conditions affecting the whole Horde affect all its members. Effects that would incapacitate a single creature should not automatically incapacitate all four.

Compact line of **4** [[goblin-warrior-xmm|Goblin Warrior]]. They all attack together and the lower the HP are, the less powerful it gets.

| HP    | Survivors | Damage Melee | Damage Ranged |
| ----- | --------- | ------------ | ------------- |
| 44-59 | 4         | 20           | 20            |
| 29-43 | 3         | 15           | 15            |
| 14-28 | 2         | 10           | 10            |
| 0-14  | 1         | 5            | 5             |


```statblock
"name": "Horde Goblin Warrior (Custom)"
"size": "Small"
"type": "fey"
"subtype": "goblinoid"
"alignment": "Chaotic Neutral"
"ac": !!int "15"
"hp": !!int "24"
"hit_dice": "8d6"
"modifier": !!int "2"
"stats":
  - !!int "8"
  - !!int "15"
  - !!int "10"
  - !!int "10"
  - !!int "8"
  - !!int "8"
"speed": "30 ft."
"skillsaves":
  - "name": "[Stealth](x_Mechanics/CLI/rules/skills.md#Stealth)"
    "desc": "+6"
"gear":
  - "[leather armor](x_Mechanics/CLI/items/leather-armor-xphb.md)"
  - "[scimitar](x_Mechanics/CLI/items/scimitar-xphb.md)"
  - "[shield](x_Mechanics/CLI/items/shield-xphb.md)"
  - "[shortbow](x_Mechanics/CLI/items/shortbow-xphb.md)"
"senses": "[Darkvision](x_Mechanics/CLI/rules/senses.md#Darkvision) 60 ft., passive\
  \ Perception 9"
"languages": "Common, Goblin"
"cr": "1"
"traits":
  - "desc": "The Horde consists of four Creatures sharing a single HP pool. Its offensive capabilities decrease as its members are killed, as described in Horde Strength below."
    "name": "Horde Formation"
"actions":
  - "desc": "*Melee Attack Roll:* +4, reach 5 ft. *Hit:* 20-15-10-5 (1d6 + 2 per surviving warrior) Slashing damage."
    "name": "Scimitar"
  - "desc": "*Ranged Attack Roll:* +4, range 80/320 ft. *Hit:* 20-15-10-5 (1d6 + 2 per surviving warrior) Piercing damage."
    "name": "Shortbow"
"bonus_actions":
  - "desc": "The goblin takes the [Disengage](x_Mechanics/CLI/rules/actions.md#Disengage) or [Hide](x_Mechanics/CLI/rules/actions.md#Hide) action."
    "name": "Nimble Escape"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/fey/token/goblin-warrior-xmm.webp"
```
^statblock