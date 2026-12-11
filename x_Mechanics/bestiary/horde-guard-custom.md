---
obsidianUIMode: preview
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Horde Guard (Custom)"
---

# Horde Guard 
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Rules for the horde:
- **Area damage:** The Horde takes damage normally. An AoE spell can potentially eliminate multiple members.
- **Single-target attacks:** Damage is applied to the shared HP pool.
- **Conditions:** Conditions affecting the whole Horde affect all its members. Effects that would incapacitate a single creature should not automatically incapacitate all four.

Compact line of **4** [[guard-xmm|Guard]]. They all attack together and the lower the HP are, the less powerful it gets.

| HP    | Survivors | Damage Melee/Ranged | 
| ----- | --------- | ------------------- |
| 44-59 | 4         | 16                  |
| 29-43 | 3         | 12                  |
| 14-28 | 2         | 8                   |
| 0-14  | 1         | 4                   |


```statblock
"name": "Horde Guard (Custom)"
"size": "Small or Medium"
"type": "humanoid"
"alignment": "Neutral"
"ac": !!int "16"
"hp": !!int "26"
"hit_dice": "6d8 + 2"
"modifier": !!int "1"
"stats":
  - !!int "13"
  - !!int "12"
  - !!int "12"
  - !!int "10"
  - !!int "11"
  - !!int "10"
"speed": "30 ft."
"skillsaves":
  - "name": "[Perception](x_Mechanics/CLI/rules/skills.md#Perception)"
    "desc": "+2"
"gear":
  - "[chain shirt](x_Mechanics/CLI/items/chain-shirt-xphb.md)"
  - "[shield](x_Mechanics/CLI/items/shield-xphb.md)"
  - "[spear](x_Mechanics/CLI/items/spear-xphb.md)"
"senses": "passive Perception 12"
"languages": "Common"
"cr": "1/2"
"traits":
  - "desc": "The Horde consists of four Creatures sharing a single HP pool. Its offensive capabilities decrease as its members are killed, as described in Horde Strength below."
    "name": "Horde Formation"
"actions":
  - "desc": "*Melee  or Ranged Attack Roll:* +3, reach 5 ft. or range 20/60 ft. *Hit:* 16-12-8-4 (1d6 + 1 per surviving guard) Piercing damage."
    "name": "Spear"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/humanoid/token/guard-xmm.webp"
```
^statblock
