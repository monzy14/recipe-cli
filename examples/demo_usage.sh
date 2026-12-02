#!/usr/bin/env bash
python main.py --help
python main.py -i data/input.txt --thickness 2.0 --sauce кетчуп --temperature 80
python main.py -i data/input.txt -m analyze --thickness 3.5 --temperature 120 -v
python main.py -i data/input.txt -m stats
