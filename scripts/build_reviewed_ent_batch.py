"""Build a manually reviewed ENT-formulation batch from a DRAP candidate CSV.

Only the registration numbers and compositions listed below are allowed. The
candidate CSV is a transient search result; this script fails if the expected
product has disappeared or a registration number maps to another product.
"""

import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path


# registration: (display brand, active ingredient, strength, dosage form, name check)
REVIEWED = {
    "118095": ("Ephasaline", "Sodium chloride", "0.65%", "Nasal drops", "Ephasaline Nasal"),
    "108659": ("Flutizaf", "Fluticasone propionate", "50 mcg", "Nasal spray", "Flutizaf Nasal"),
    "060628": ("Mac's", "Sodium chloride", "0.65%", "Nasal spray", "Mac’s Nasal"),
    "026135": ("Xolisan", "Xylometazoline hydrochloride", "1 mg/ml", "Nasal spray", "Xolisan Nasal"),
    "031230": ("Xylonas", "Xylometazoline hydrochloride", "15.75 mg/15 ml", "Nasal solution", "XYLONAS Nasal"),
    "023329": ("Xynosine Children's Formula", "Xylometazoline hydrochloride", "0.05%", "Nasal drops", "Xynosine Nasal Drops"),
    "050100": ("Anticip", "Ciprofloxacin", "0.3%", "Ear drops", "ANTICIP Ear"),
    "092607": ("Cinox-D", "Ciprofloxacin + dexamethasone", "3 mg/ml + 1 mg/ml", "Ear drops", "Cinox - D - Ear"),
    "092606": ("Cinox", "Ciprofloxacin", "3 mg/ml", "Ear drops", "Cinox Ear"),
    "032485": ("Cipotic", "Ciprofloxacin", "3 mg/ml", "Ear drops", "Cipotic Ear"),
    "070817": ("Ephagent", "Gentamicin", "0.3%", "Eye/ear drops", "Ephagent Eye and Ear"),
    "013895": ("Gentacil", "Gentamicin", "0.3%", "Eye/ear drops", "GENTACIL EYE/EAR"),
    "027166": ("Gentic", "Gentamicin", "0.3%", "Eye/ear drops", "Gentic 0.3% Eye/Ear"),
    "004298": ("Genticyn HC", "Gentamicin + hydrocortisone acetate", "0.3% + 1%", "Eye/ear drops", "Genticyn HC Eye/Ear"),
    "085209": ("I-Gent", "Gentamicin", "0.3%", "Eye/ear drops", "I-Gent Eye/Ear"),
    "026254": ("Kunoxy", "Ofloxacin", "3 mg/ml", "Ear drops", "Kunoxy Ear"),
    "026255": ("Kunoxy Plus", "Ofloxacin", "6 mg/ml", "Ear drops", "Kunoxy Plus Ear"),
    "024440": ("Oflocin", "Ofloxacin", "0.3%", "Ear drops", "Oflocin Ear Drops 0.3%"),
    "024441": ("Oflocin", "Ofloxacin", "0.6%", "Ear drops", "Oflocin Ear Drops 0.6%"),
    "040621": ("Otocip", "Ciprofloxacin", "3 mg/ml", "Ear drops", "Otocip Ear"),
    "026137": ("Otoflox", "Ofloxacin", "0.3%", "Ear drops", "Otoflox 0.3% Ear"),
    "026138": ("Otoflox", "Ofloxacin", "0.6%", "Ear drops", "Otoflox 0.6% Ear"),
    "075899": ("Amesure", "Ciprofloxacin", "0.3%", "Otic drops", "Amesure Otic"),
    "073452": ("Prolotic", "Ciprofloxacin", "0.3%", "Otic drops", "Prolotic Otic"),
    "004451": ("Betadine", "Povidone-iodine", "1.10% w/v", "Gargle/mouthwash", "BETADINE GARGLE"),
}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: build_reviewed_ent_batch.py DRAP_CANDIDATES.csv")
    with open(sys.argv[1], newline="", encoding="utf-8") as handle:
        candidates = {r["registration_number"]: r for r in csv.DictReader(handle)}
    output = Path(__file__).resolve().parents[1] / "data" / "brands"
    for registration, (brand, generic, strength, form, expected) in REVIEWED.items():
        row = candidates.get(registration)
        if not row or expected.casefold() not in row["product_name"].casefold():
            raise RuntimeError(f"Missing or mismatched DRAP record {registration}: {expected}")
        effective = datetime.strptime(row["effective_from"], "%d %b, %Y").date().isoformat()
        record = {
            "brand_name": brand,
            "generic_name": generic,
            "strength": strength,
            "dosage_form": form,
            "pack_size": row["pack_size"],
            "manufacturer": row["manufacturer"],
            "registration_number": registration,
            "source_product_name": row["product_name"],
            "source_url": "https://e.dra.gov.pk/public/price",
            "source_name": "DRAP Pharmaceutical Product Price Index",
            "source_effective_date": effective,
            "verification_status": "source-listed",
        }
        path = output / f"ent_drap_{registration}.json"
        path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(REVIEWED)} reviewed brand records")


if __name__ == "__main__":
    main()
