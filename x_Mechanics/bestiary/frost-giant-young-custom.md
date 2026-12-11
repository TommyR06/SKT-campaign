---
obsidianUIMode: preview
cssclasses:
- json5e-monster
tags:
- ttrpg-cli/compendium/src/5e/xmm
- ttrpg-cli/monster/cr/8
- ttrpg-cli/monster/environment/arctic
- ttrpg-cli/monster/environment/mountain
- ttrpg-cli/monster/size/huge
- ttrpg-cli/monster/type/giant
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Young Frost Giant"
---
# [Frost Giant](x_Mechanics/CLI/bestiary/giant/frost-giant-xmm.md)
*Source: Monster Manual (2024) p. 124. Available in the <span title='Systems Reference Document (5.2)'>SRD</span> and the Free Rules (2024)*  

## Frost Giant

*Giant of the Ice and Snow*

- **Habitat.** Arctic, Mountain  
- **Treasure.** [Armaments](x_Mechanics/CLI/tables/random-magic-items-armaments.md)  

From glacial mountain heights and vast tundras rise the homes of frost giants. These giants have skin and hair of icy hues. Their natural immunity to cold allows them to flourish in places inhospitable to most other creatures. They use this resilience to aid them when hunting and in combat, bolstering their allies with chilling war cries.

Frost giants often travel far to find food and goods. This leads many to become raiders and earn violent reputations. Others live more peaceably by hunting titanic game or creating sanctuaries from the cold (frequently featuring hot springs or snowy contests). Frost giants sometimes forge partnerships with icy Fey or fire giants dwelling underground, serving as guardians to their realms in exchange for treasure, weapons, and crafts.

> [!quote] A quote from Jarl Grugnur, Frost Giant  
> 
> The small folk have barely anything worth looting, so they shouldn't much mind when we take it from them.


```statblock
"name": "Young Frost Giant (Custom)"
"size": "Huge"
"type": "giant"
"alignment": "Neutral Evil"
"ac": !!int "15"
"hp": !!int "149"
"hit_dice": "13d12 + 65"
"modifier": !!int "2"
"stats":
  - !!int "20"
  - !!int "10"
  - !!int "18"
  - !!int "9"
  - !!int "12"
  - !!int "12"
"speed": "40 ft."
"saves":
  - "strenght": !!int "7"
  - "constitution": !!int "6"
  - "wisdom": !!int "3"
  - "charisma": !!int "4"
"skillsaves":
  - "name": "[Athletics](x_Mechanics/CLI/rules/skills.md#Athletics)"
    "desc": "+9"
  - "name": "[Perception](x_Mechanics/CLI/rules/skills.md#Perception)"
    "desc": "+3"
"damage_immunities": "cold"
"senses": "passive Perception 13"
"languages": "Giant"
"cr": "8"
"actions":
  - "desc": "The giant makes two attacks, using Frost Axe or Great Bow in any combination."
    "name": "Multiattack"
  - "desc": "*Melee Attack Roll:* +7, reach 10 ft. Hit: 10 (1d10 + 5) Slashing damage plus 2 (1d4) Cold damage. Once per turn, when the attack hits a Large or smaller creature, the target must succeed on a DC 14 Strength or Dexterity saving throw (target's choice) or be pushed 5 feet in a direction chosen by the giant."
    "name": "Frost Harpoon"
  - "desc": "*Ranged Attack Roll:* +7 to hit, range 30/120 ft. Hit: 10 (1d10 + 5) Piercing damage. The target must succeed on a DC 14 Strength or Dexterity saving throw or become Grappled by the attached rope (escape DC 14). The giant can use a Bonus Action on subsequent turns to pull the target 5 feet toward itself. The harpoon rope can be severed (AC 12, 10 HP)."
    "name": "**Harpoon**"
"bonus_actions":
  - "desc": "The giant or one creature of its choice that can see or hear it gains\
      \ 16 (2d10 + 5) [Temporary Hit Points](x_Mechanics/CLI/rules/variant-rules/temporary-hit-points-xphb.md)\
      \ and has [Advantage](x_Mechanics/CLI/rules/variant-rules/advantage-xphb.md)\
      \ on attack rolls until the start of the giant's next turn."
    "name": "War Cry (Recharge 5-6)"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/giant/token/frost-giant-xmm.webp"
```
^statblock

## Environment

arctic, mountain