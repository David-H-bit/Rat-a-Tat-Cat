# Rat-a-Tat-Cat

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Status](https://img.shields.io/badge/status-completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)

A Python implementation of the classic Rat-a-Tat-Cat card game where players compete to achieve the lowest score over six rounds.

## Features

- **Multi-round gameplay**: Six-round game system with cumulative scoring
- **Player vs Computer**: Challenge an AI opponent with basic strategic logic (keeps picking cards until it has a score lower than 10 currently)
- **Card management**: Draw and replace mechanics with only 2 cards being visible
- **Score calculation**: After the 6 rounds, all the scores of each round are totaled into a final score and whoever has the lowest score, wins

## Current Status

This project is **finished** but it has some polishing issues that I might return to later:

- Action cards (Swap, Peek, Take 2) are not implemented for the computer AI
- Code is overall messy and all over the place, some DRY that could/should be cleaned up

## How to Run

```bash
python rat_a_tat_cat.py
```

## Gameplay

Each player starts with 4 cards (2 face-down). Players take turns drawing cards and deciding whether to replace existing cards. The goal is to achieve the lowest total score across six rounds. There are three action cards; Take 2 let's you take 2 cards before your turn ends, swap lets you swap one of your cards with the card of the computer, peek let's you see a hidden card of your deck.

---

*A Python project exploring card game mechanics and turn-based gameplay logic.*
