# Wi-Fi Dies, One Sentence: The Funny Backup Plan

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Entry](https://img.shields.io/badge/Entry-One%20Sentence-orange)

A one-sentence funny backup plan for when Wi-Fi dies, built for a make.fun one-liner contest.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-wifi python3 main.py
cat /tmp/out-wifi/entry.txt
```

The program asserts the entry is at most 140 characters and writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR`.
