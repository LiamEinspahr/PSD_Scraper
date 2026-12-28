# This file contains global paths used across the application

from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent  # this file is in globals/, so go up one more folder
STATIC_TEXT_HANDLER_DIR = PROJECT_ROOT / "static_text"
SPRITS_HANDLER_DIR = PROJECT_ROOT / "sprites"
POKEMON_DIR = PROJECT_ROOT / "pokemon"
