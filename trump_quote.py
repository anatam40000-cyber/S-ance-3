#!/usr/bin/env python3
"""Génère des citations aléatoires depuis https://api.whatdoestrumpthink.com/api/ .

Usage:
  python3 trump_quote.py         # une citation
  python3 trump_quote.py -n 5    # cinq citations
  python3 trump_quote.py -n 3 -s out.txt  # sauvegarde dans out.txt
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Optional

API_URL = "https://api.whatdoestrumpthink.com/api/v1/quotes/random"

try:
	import requests  # type: ignore
except Exception:
	requests = None

import urllib.request


def fetch_quote() -> str:
	"""Récupère une citation depuis l'API et renvoie le texte."""
	if requests:
		resp = requests.get(API_URL, timeout=10)
		resp.raise_for_status()
		data = resp.json()
	else:
		with urllib.request.urlopen(API_URL, timeout=10) as r:
			data = json.loads(r.read())

	# L'API renvoie normalement {"message": "..."}
	if isinstance(data, dict):
		return data.get("message") or data.get("quote") or json.dumps(data, ensure_ascii=False)
	return str(data)


def main(argv: Optional[list[str]] = None) -> int:
	p = argparse.ArgumentParser(description="Génère des citations aléatoires depuis api.whatdoestrumpthink.com")
	p.add_argument("-n", "--count", type=int, default=1, help="Nombre de citations à récupérer")
	p.add_argument("-s", "--save", type=str, help="Fichier pour enregistrer les citations")
	args = p.parse_args(argv)

	quotes: list[str] = []

	for _ in range(max(1, args.count)):
		try:
			q = fetch_quote()
		except Exception as e:
			print(f"Erreur lors de la requête: {e}", file=sys.stderr)
			return 2
		print(q)
		quotes.append(q)

	if args.save:
		try:
			with open(args.save, "w", encoding="utf-8") as f:
				for q in quotes:
					f.write(q + "\n")
			print(f"Enregistré dans {args.save}")
		except Exception as e:
			print(f"Erreur d'écriture du fichier: {e}", file=sys.stderr)
			return 3

	return 0


if __name__ == "__main__":
	raise SystemExit(main())

