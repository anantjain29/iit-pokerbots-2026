import os
import sys

# Paths are absolute so the engine can be started from any directory.
STAGE_DIR = os.path.dirname(os.path.abspath(__file__))

PYTHON_CMD = sys.executable
GAME_LOG_FOLDER = os.path.join(STAGE_DIR, 'logs')

BOTS_FOLDER = os.path.join(STAGE_DIR, 'bots')

# Bot files are relative to BOTS_FOLDER, e.g. 'experiments/bot_meta.py'.
BOT_1_NAME = 'FinalA'
BOT_1_FILE_NAME = 'final_bot.py'

BOT_2_NAME = 'FinalB'
BOT_2_FILE_NAME = 'final_bot.py'
