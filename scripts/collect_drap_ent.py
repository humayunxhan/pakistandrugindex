"""Collect public DRAP price-index candidates for human ENT catalogue review.

Run manually. This does not modify medicine or brand records and does not
assert that a listing is currently marketed, safe, or clinically appropriate.
"""

import csv
import re
import sys
import time
from pathlib import Path

import requests
from lxml import html

BASE = "https://e.dra.gov.pk/public/price"
TERMS = (
    "nasal", "ear drops", "ear spray", "otic", "throat", "gargle",
    "xylometazoline", "oxymetazoline", "fluticasone", "mometasone",
    "azelastine", "levocetirizine", "fexofenadine", "cetirizine",
    "desloratadine", "loratadine", "montelukast", "benzydamine",
    "ciprofloxacin", "ofloxacin", "amoxicillin", "azithromycin",
)


def clean(value):
    return " ".join(value.split())


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: collect_drap_ent.py OUTPUT.csv")
    output = Path(sys.argv[1])
    session = requests.Session()
    landing = session.get(BASE, timeout=30)
    landing.raise_for_status()
    token = re.search(r'name="_token" value="([^"]+)', landing.text)
    if not token:
        raise RuntimeError("DRAP search form changed; refusing to guess results")

    rows = {}
    for term in TERMS:
        response = session.post(
            BASE + "/find", data={"_token": token.group(1), "query": term}, timeout=30
        )
        response.raise_for_status()
        document = html.fromstring(response.text)
        for tr in document.xpath("//table/tbody/tr"):
            cells = [clean(td.text_content()) for td in tr.xpath("./td")]
            if len(cells) < 7 or not re.fullmatch(r"\d{3,}", cells[1]):
                continue
            registration = cells[1]
            rows.setdefault(registration, {
                "product_name": cells[0],
                "registration_number": registration,
                "manufacturer": cells[2],
                "category": cells[3],
                "pack_size": cells[4],
                "listed_price": cells[5],
                "effective_from": cells[6],
                "matched_terms": set(),
                "source_url": BASE,
                "review_status": "unreviewed",
            })["matched_terms"].add(term)
        print(f"{term}: {len(document.xpath('//table/tbody/tr'))} visible rows", file=sys.stderr)
        time.sleep(1)

    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(next(iter(rows.values())).keys()))
        writer.writeheader()
        for record in rows.values():
            record["matched_terms"] = "; ".join(sorted(record["matched_terms"]))
            writer.writerow(record)
    print(f"Wrote {len(rows)} unreviewed candidate rows to {output}")


if __name__ == "__main__":
    main()
