---
obsidianUIMode: preview
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Insert Monster (Custom)"
---

# Creature Name
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Creature description.

> [!Todo]
> Add this monster to the `/x_Mechanics/bestiary` folder to reference it from FantasyStatblocks.




```statblock
"name": "Creature Nanme"
"size": "string"
"type": "string"
"alignment": "string"
"ac": !!int "13"
"hp": !!int "105"
"hit_dice": "10d12 + 40"
"modifier": !!int "2"
"stats":
  - !!int "21"
  - !!int "8"
  - !!int "19"
  - !!int "5"
  - !!int "9"
  - !!int "6"
"speed": "40 ft."
"skillsaves":
  - "name": "[Perception](x_Mechanics/CLI/rules/skills.md#Perception)"
    "desc": "+2"
"senses": "passive Perception 12"
"languages": "string"
"cr": "5"
"actions":
  - "desc": "The giant makes two attacks, using Tree Club or Trash Lob in any combination."
    "name": "Multiattack"
  - "desc": "*Melee Attack Roll:* +8, reach 10 ft. *Hit:* 18 (3d8 + 5) Bludgeoning\
      \ damage. If the target is a Large or smaller creature, it has the [Prone](x_Mechanics/CLI/rules/conditions.md#Prone)\
      \ condition."
    "name": "Tree Club"
  - "desc": "*Ranged Attack Roll:* +8, range 60/240 ft. *Hit:* 16 (2d10 + 5) Bludgeoning\
      \ damage, and the target has the [Poisoned](x_Mechanics/CLI/rules/conditions.md#Poisoned)\
      \ condition until the end of its next turn."
    "name": "Trash Lob"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/giant/token/hill-giant-xmm.webp"
```
^statblock