"""Make answer checking ignore formatting: case, spaces, thousands commas, percent."""
import re


def normalize(s: str) -> str:
    s = (s or '').lower().replace('\u00a0', ' ').replace('\u202f', ' ')
    s = re.sub(r'(?<=\d),(?=\d{3})', '', s)          # 50,000 -> 50000
    s = re.sub(r'\s*(per ?cent|%)', '%', s)          # 5 %, 5 percent -> 5%
    return re.sub(r'\s+', ' ', s).strip()
