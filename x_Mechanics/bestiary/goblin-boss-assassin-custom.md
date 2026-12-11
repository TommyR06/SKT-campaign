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
"name": "Hobgoblin Warrior (XMM)"
"size": "Medium"
"type": "fey"
"subtype": "goblinoid"
"alignment": "Lawful Evil"
"ac": !!int "18"
"hp": !!int "11"
"hit_dice": "2d8 + 2"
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
"cr": "1/2"
"traits":
  - "desc": "The hobgoblin has [Advantage](x_Mechanics/CLI/rules/variant-rules/advantage-xphb.md)\
      \ on an attack roll against a creature if at least one of the hobgoblin's allies\
      \ is within 5 feet of the creature and the ally doesn't have the [Incapacitated](x_Mechanics/CLI/rules/conditions.md#Incapacitated)\
      \ condition."
    "name": "Pack Tactics"
"actions":
  - "desc": "*Melee Attack Roll:* +3, reach 5 ft. *Hit:* 12 (2d10 + 1) Slashing\
      \ damage."
    "name": "Longsword"
  - "desc": "*Ranged Attack Roll:* +3, range 150/600 ft. *Hit:* 5 (1d8 + 1) Piercing\
      \ damage plus 7 (3d4) Poison damage."
    "name": "Longbow"
"source":
  - "XMM"
"image": "x_Mechanics/CLI/bestiary/fey/token/hobgoblin-warrior-xmm.webp"
```
^statblock