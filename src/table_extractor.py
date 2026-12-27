"""Turn Surya OCR output (results.json) into structured land-record JSON."""
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

DIGITS = str.maketrans("०१२३४५६७८९٠١٢٣٤٥٦٧٨٩", "0123456789" * 2)

LOCATION = re.compile(
    r"जिला\s*[:\-]\s*([^,]+),\s*तहसील\s*[:\-]\s*([^,]+),\s*"
    r"(?:गांव|गाँव|ग्राम)\s*[:\-]\s*([^,]+?)\s*(?=$|अभिलेख|वर्तमान)"
)


def clean(value):
    value = " ".join(str(value).replace("✓", " ").split()).translate(DIGITS)
    return value or None


def empty_location():
    return {"district": None, "tehsil": None, "village": None}


KEEP = {"p", "h1", "h2", "h3", "h4", "table", "thead", "tbody", "tr", "th", "td", "br", "b", "i"}


def safe_html(html):
    """Keep only text and table layout, so the page is safe to show in a browser."""
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup.find_all(["script", "style"]):
        tag.decompose()
    for tag in soup.find_all(True):
        if tag.name not in KEEP:
            tag.unwrap()
            continue
        tag.attrs = {
            k: v for k, v in tag.attrs.items()
            if k in ("rowspan", "colspan") and str(v).isdigit()
        }
    return str(soup)


def table_grid(table):
    """Expand rowspan/colspan so every row has its cells in the right column."""
    grid = {}
    rows = table.find_all("tr")
    for r, row in enumerate(rows):
        c = 0
        for cell in row.find_all(["td", "th"]):
            while (r, c) in grid:
                c += 1
            text = cell.get_text(" ", strip=True)
            rowspan = int(cell.get("rowspan", 1))
            colspan = int(cell.get("colspan", 1))
            for dr in range(rowspan):
                for dc in range(colspan):
                    grid[(r + dr, c + dc)] = text if dr == 0 and dc == 0 else ""
            c += colspan
    width = max((c for _, c in grid), default=-1) + 1
    return [[grid.get((r, c), "") for c in range(width)] for r in range(len(rows))]


def read_locations(soup, result):
    for element in soup.find_all(["p", "div", "h1", "h2", "h3", "h4"]) or [soup]:
        if element.find("table"):
            continue
        text = " ".join(element.get_text(" ").split())
        for match in LOCATION.finditer(text):
            before = text[: match.start()]
            is_record = before.rfind("अभिलेख") > before.rfind("वर्तमान")
            key = "record_location" if is_record else "current_location"
            result[key] = dict(
                zip(("district", "tehsil", "village"), map(clean, match.groups()))
            )


def read_table(table, page_number, result):
    grid = table_grid(table)
    # The row "(1) (2) (3) ..." marks where the data starts.
    start = next(
        (i for i, row in enumerate(grid)
         if [clean(x) for x in row[:3]] == ["(1)", "(2)", "(3)"]),
        None,
    )
    if start is None:
        result["warnings"].append(f"Page {page_number}: unrecognised table, skipped")
        return

    records, total = [], None
    for row in grid[start + 1:]:
        cells = [clean(x) for x in row] + [None] * 6
        serial, area, owner, related, crop, crop_area = cells[:6]
        if serial and serial.isdigit():
            records.append({
                "page": page_number,
                "serial_number": serial,
                "plot_area": area,
                "landowner_details": owner,
                "related_owner_details": related,
                "crop_name": crop,
                "crop_area": crop_area,
            })
        elif area:
            total = area  # summary row at the bottom of the table

    result["land_records"].extend(records)

    try:
        added = round(sum(float(r["plot_area"]) for r in records), 3)
        if total and abs(added - float(total)) > 0.005:
            result["warnings"].append(
                f"Page {page_number}: rows add up to {added}, "
                f"but the table total says {total}. Please check."
            )
    except (TypeError, ValueError):
        result["warnings"].append(f"Page {page_number}: an area value is not a number")


def extract(ocr):
    result = {
        "current_location": empty_location(),
        "record_location": empty_location(),
        "land_records": [],
        "warnings": [],
        "document_html": [],  # one full page each, with headings and tables
    }
    pages = [page for group in ocr.values() for page in group]
    for number, page in enumerate(pages, start=1):
        html = "".join(block.get("html") or "" for block in page["blocks"])
        soup = BeautifulSoup(html, "html.parser")
        result["document_html"].append(safe_html(html))
        read_locations(soup, result)
        for table in soup.find_all("table"):
            read_table(table, number, result)
    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python src/table_extractor.py <results.json>")
    source = Path(sys.argv[1])
    output = extract(json.loads(source.read_text(encoding="utf-8")))
    target = source.with_name("record.json")
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(output, ensure_ascii=False, indent=2))
    print("\nSaved to:", target)