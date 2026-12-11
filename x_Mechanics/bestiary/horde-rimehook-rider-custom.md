---
obsidianUIMode: preview
cssclasses:
- json5e-monster
tags:
- ttrpg-cli/compendium/src/5e/wdh
- ttrpg-cli/monster/cr/2
- ttrpg-cli/monster/size/medium
- ttrpg-cli/monster/type/humanoid/any-race
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Horde of Rimehook Riders"
---

# Hoard of Rimehook Riders (Custom)
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Rules for the horde:
- **Area damage:** The Horde takes damage normally. An AoE spell can potentially eliminate multiple members.
- **Single-target attacks:** Damage is applied to the shared HP pool.
- **Conditions:** Conditions affecting the whole Horde affect all its members. Effects that would incapacitate a single creature should not automatically incapacitate all four.

Compact line of **4** [[rimehook-rider-custom|Rimehook Rider]]. They all attack together and the lower the HP are, the less powerful it gets.

| HP    | Survivors | Damage Melee | Damage Ranged |
| ----- | --------- | ------------ | ------------- |
| 44-59 | 4         | 20           | 20            |
| 29-43 | 3         | 15           | 15            |
| 14-28 | 2         | 10           | 10            |
| 0-14  | 1         | 5            | 5             |


```statblock
"name": "Rimehook Rider (Custom)"
"size": "Medium"
"type": "humanoid"
"subtype": "any race"
"alignment": "Any alignment"
"ac": !!int "14"
"ac_class": "(leather armor)"
"hp": !!int "59"
"hit_dice": "14d6 + 2"
"modifier": !!int "2"
"stats":
  - !!int "14"
  - !!int "15"
  - !!int "14"
  - !!int "10"
  - !!int "12"
  - !!int "10"
"speed": "30 ft."
"skillsaves":
  - "name": "[Animal Handling](x_Mechanics/CLI/rules/skills.md#Animal%20Handling)"
    "desc": "+3"
  - "name": "[Athletics](x_Mechanics/CLI/rules/skills.md#Athletics)"
    "desc": "+4"
  - "name": "[Perception](x_Mechanics/CLI/rules/skills.md#Perception)"
    "desc": "+3"
"gear":
  - "[dagger](x_Mechanics/CLI/items/dagger-xphb.md)"
  - "[lance](x_Mechanics/CLI/items/lance-xphb.md)"
"senses": "passive Perception 13"
"languages": "any one language (usually Common)"
"cr": "2"
"actions":
  - "desc": "*Ranged Weapon Attack:* +4 to hit, range 20/60 ft. Hit: 20-15-10-5 (1d6 + 2) Piercing damage. On a hit, the target must succeed on a DC 12 Strength saving throw or be pulled 5 feet towards the raider."
    "name": "Hand Harpoon"
  - "desc": "As an action, the raider attempts to shove a creature within 5 feet. The target makes a DC 12 Strength or Dexterity saving throw. On a failure, it is pushed 5 feet."
    "name": "Shove"
  - "desc": "*Ranged attack*: range 15/30 ft. The target must succeed on a DC 12 Dexterity saving throw or become Restrained. The target or an adjacent ally can use an action to free it with a DC 12 Strength (Athletics) check. Alternatively, the net can be destroyed (AC 10, 5 HP)."
    "name": "**Capture Net (one raider only)"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/humanoid/token/griffon-cavalry-rider-wdh.webp"
```
^statblock