# Rat-a-Tat-Cat

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Status](https://img.shields.io/badge/status-in%20development-yellow?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)

A Python implementation of the classic Rat-a-Tat-Cat card game where players compete to achieve the lowest score over three rounds.

## Features

- **Multi-round gameplay**: Three-round tournament system with cumulative scoring
- **Player vs Computer**: Challenge an AI opponent with basic strategic logic
- **Card management**: Draw and replace mechanics with partial hand visibility
- **Score calculation**: Automatic scoring with lowest total wins

## Current Status

This project is **work in progress** with several known issues:

- Action cards (Swap, Peek, Take 2) are not fully implemented
- Code contains variable shadowing and could benefit from better DRY principles
- Game flow and turn sequence could be clearer
- Computer AI strategy needs refinement

## How to Run

```bash
python rat_a_tat_cat.py
```

## Gameplay

Each player starts with 4 cards (2 face-down). Players take turns drawing cards and deciding whether to replace existing cards. The goal is to achieve the lowest total score across three rounds.

---

*A Python project exploring card game mechanics and turn-based gameplay logic.*