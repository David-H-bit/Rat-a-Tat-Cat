# Rat-a-Tat-Cat

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Status](https://img.shields.io/badge/status-in%20development-yellow?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)

A Python implementation of the classic Rat-a-Tat-Cat card game where players compete to achieve the lowest score over six rounds (currently only 3 rounds as a simple placeholder/testing number).

## Features

- **Multi-round gameplay**: Six-round game system with cumulative scoring
- **Player vs Computer**: Challenge an AI opponent with basic strategic logic (keeps picking cards until it has a score lower than 10 currently)
- **Card management**: Draw and replace mechanics with only 2 cards being visible
- **Score calculation**: After the 6 rounds, all the scores of each round are totaled into a final score and whoever has the lowest score, wins

## Current Status

This project is **work in progress** with several known issues:

- Action cards (Swap, Peek, Take 2) are not implemented
- Code contains variable shadowing and needs better DRY principles
- Game flow and turn sequence a bit messy
- Computer AI strategy needs to be improved (maybe)

## How to Run

```bash
python rat_a_tat_cat.py
```

## Gameplay

Each player starts with 4 cards (2 face-down). Players take turns drawing cards and deciding whether to replace existing cards. The goal is to achieve the lowest total score across six rounds.

---

*A Python project exploring card game mechanics and turn-based gameplay logic.*
