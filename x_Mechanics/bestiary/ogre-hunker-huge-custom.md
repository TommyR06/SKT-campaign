---
obsidianUIMode: preview
statblock: inline
statblock-link: "#^statblock"
aliases:
- "Ogre Hunker Huge (Custom)"
---

# Ogre Hunker Huge
*Source: Homebrew

- **Habitat.** N/A 
- **Treasure.** 

Reskin of [[hill-giant-xmm]] from 2024 but as a Ogre and with Goblin on a platform on his back. 

Creatures on platform on the back (up to 2 Medium or 4 Small), have **Three-Quarters Cover** (+5 AC)


```statblock
"name": "Ogre Hunker Huge (Custom)"
"size": "Huge"
"type": "giant"
"alignment": "Chaotic Evil"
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
"languages": "Giant"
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
  - "desc": "*Ranged Weapon Attack:* +3 to hit, range 150/600 ft. (can't hit targets\
      \ within 30 feet of the hucker), one target. Hit: 5 (2d4) bludgeoning damage,\
      \ or 10 (4d4) piercing damage if the projectile is wearing a spiked helmet.\
      \ *Hit or Miss:* The goblin projectile takes 1d6 bludgeoning damage per 10\
      \ feet it travels through the air (maximum 20d6)."
    "name": "Goblin Projectile"
"source":
  - "Custom"
"image": "x_Mechanics/CLI/bestiary/giant/token/ogre-goblin-hucker-skt.webp"
```
^statblock