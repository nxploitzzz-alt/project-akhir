"""Adapter untuk tiga sumber katalog buku publik.

Semua hasil dinormalisasi menjadi struktur yang sama agar mudah ditampilkan
oleh aplikasi terminal. Modul ini hanya mengambil metadata dan tautan sumber,
BUKAN menyalin isi buku berhak cipta.
"""
from __future__ import annotations

import re
import requests
from urllib.parse import quote

TIMEOUT = 15
HEADERS = {
    "User-Agent": "TerminalNovelLibrary/1.0 (personal learning project; contact: local-user)"
}


def _get_json(url: str, params: dict | None = None):
    response = requests.get(url, params=params, headers=HEADERS, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def _text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(str(x) for x in value if x)
    return str(value).strip()


def _make_result(source, title, authors=None, year=None, categories=None,
                 url="", cover="", description="", isbn=""):
    title = _text(title)
    if not title:
        return None
    return {
        "source": source,
        "judul": title,
        "penulis": _text(authors) or "Tidak diketahui",
        "tahun": _text(year) or "Tidak diketahui",
        "genre": _text(categories) or "Tidak diketahui",
        "url": url or "",
        "sampul": cover or "",
        "deskripsi": _text(description),
        "isbn": _text(isbn),
    }


def _extract_records(payload):
    """Menerima beberapa bentuk JSON: list, atau dict berisi list data."""
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("books", "items", "results", "docs", "data", "records"):
            value = payload.get(key)
            if isinstance(value, list):
                return value
        # Beberapa indeks statis menyimpan baris sebagai object keyed by ID.
        if payload and all(isinstance(v, dict) for v in payload.values()):
            return list(payload.values())
    return []


def search_buku_indonesia(query: str, limit: int = 20):
    """Cari di indeks metadata Buku Indonesia (statis, tanpa API key)."""
    url = "https://khrlanamm.github.io/buku-indonesia/api/v1/search-index.json"
    payload = _get_json(url)
    records = _extract_records(payload)
    needle = query.casefold().strip()
    results = []
    for book in records:
        if not isinstance(book, dict):
            continue
        title = book.get("title") or book.get("judul") or ""
        authors = book.get("authors") or book.get("author") or book.get("penulis") or []
        categories = book.get("categories") or book.get("category") or book.get("kategori") or []
        searchable = " ".join([_text(title), _text(authors), _text(categories)]).casefold()
        if needle not in searchable:
            continue
        openlibrary = book.get("openLibrary") or {}
        olid_url = book.get("openLibraryUrl") or (
            "https://openlibrary.org/books/" + str(openlibrary.get("edition"))
            if openlibrary.get("edition") else ""
        )
        cover = book.get("coverUrl") or ""
        if not cover and openlibrary.get("coverId"):
            cover = f"https://covers.openlibrary.org/b/id/{openlibrary['coverId']}-M.jpg"
        item = _make_result(
            "Buku Indonesia", title, authors,
            book.get("year") or book.get("publication_year"), categories,
            olid_url or "https://khrlanamm.github.io/buku-indonesia/",
            cover, book.get("description") or book.get("subtitle"),
            book.get("isbn13") or book.get("isbn10") or book.get("isbn")
        )
        if item:
            results.append(item)
        if len(results) >= limit:
            break
    return results


def search_google_books(query: str, limit: int = 20):
    """Cari metadata buku berbahasa Indonesia melalui Google Books."""
    url = "https://www.googleapis.com/books/v1/volumes"
    payload = _get_json(url, {
        "q": query,
        "langRestrict": "id",
        "printType": "books",
        "maxResults": min(max(limit, 1), 40),
        "orderBy": "relevance",
    })
    results = []
    for book in payload.get("items", []):
        info = book.get("volumeInfo", {})
        language = info.get("language", "")
        # langRestrict=id sudah diterapkan; pemeriksaan ini mencegah hasil
        # non-Indonesia jika metadata bahasa tersedia secara eksplisit.
        if language and language.lower() not in ("id", "ind"):
            continue
        image_links = info.get("imageLinks", {})
        item = _make_result(
            "Google Books", info.get("title"), info.get("authors"),
            info.get("publishedDate"), info.get("categories"),
            info.get("infoLink") or f"https://books.google.com/books?id={book.get('id', '')}",
            image_links.get("thumbnail") or image_links.get("smallThumbnail", ""),
            info.get("description", ""),
            (info.get("industryIdentifiers") or [{}])[0].get("identifier", "")
        )
        if item:
            results.append(item)
    return results


def search_open_library(query: str, limit: int = 20):
    """Cari katalog Open Library, memprioritaskan edisi bahasa Indonesia."""
    url = "https://openlibrary.org/search.json"
    payload = _get_json(url, {
        "q": query,
        "language": "ind",
        "fields": "title,author_name,first_publish_year,subject,cover_i,key,language,isbn",
        "limit": min(max(limit, 1), 100),
    })
    results = []
    for book in payload.get("docs", []):
        languages = book.get("language") or []
        # Parameter language=ind dipakai di request; jika metadata bahasa
        # tersedia, pastikan hasil memang punya kode Indonesia.
        if languages and "ind" not in languages:
            continue
        key = book.get("key", "")
        cover_id = book.get("cover_i")
        cover = f"https://covers.openlibrary.org/b/id/{cover_id}-M.jpg" if cover_id else ""
        item = _make_result(
            "Open Library", book.get("title"), book.get("author_name"),
            book.get("first_publish_year"), book.get("subject", [])[:4],
            f"https://openlibrary.org{key}" if key else "https://openlibrary.org/",
            cover, "", (book.get("isbn") or [""])[0]
        )
        if item:
            results.append(item)
    return results
