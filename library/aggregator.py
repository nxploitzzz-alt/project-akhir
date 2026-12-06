"""Menjalankan pencarian provider secara paralel dan menghapus duplikat."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import re
import unicodedata

from .providers import (
    search_buku_indonesia,
    search_google_books,
    search_open_library,
)

PROVIDERS = (
    ("Buku Indonesia", search_buku_indonesia),
    ("Google Books", search_google_books),
    ("Open Library", search_open_library),
)


def _normal(value):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def _dedupe_key(item):
    isbn = re.sub(r"[^0-9Xx]", "", item.get("isbn", ""))
    if len(isbn) in (10, 13):
        return "isbn:" + isbn
    return "title-author:" + _normal(item.get("judul")) + "|" + _normal(item.get("penulis"))


def search_all_sources(query: str, per_source: int = 15):
    """Return (results, errors). Provider failure does not stop other sources."""
    results = []
    errors = []
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = {
            executor.submit(func, query, per_source): name
            for name, func in PROVIDERS
        }
        for future in as_completed(futures):
            name = futures[future]
            try:
                results.extend(future.result())
            except Exception as exc:
                errors.append(f"{name}: {exc}")
    unique = {}
    for item in results:
        key = _dedupe_key(item)
        if key not in unique:
            unique[key] = item
        else:
            # Prioritaskan hasil dengan sampul/deskripsi/ISBN yang lebih lengkap.
            old = unique[key]
            for field in ("sampul", "deskripsi", "isbn"):
                if not old.get(field) and item.get(field):
                    old[field] = item[field]
            old["sumber_lain"] = sorted(set(old.get("sumber_lain", []) + [item["source"]]))
    return list(unique.values()), errors
