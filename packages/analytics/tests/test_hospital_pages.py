"""Tests for the generated hospital and state pages under ``web/hospitals/``."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
WEB = ROOT / "web"
sys.path.insert(0, str(ROOT / "scripts"))

import build_hospital_pages  # noqa: E402


@pytest.fixture(scope="module")
def ranked_index() -> dict:
    return json.loads((WEB / "data" / "charity_care_gap_index_2022.json").read_text())


def test_hospital_slugs_are_unique_and_avoid_state_slugs(ranked_index) -> None:
    slugs = build_hospital_pages.assign_hospital_slugs(ranked_index["rows"])
    assert len(slugs) == len(ranked_index["rows"])
    assert len(set(slugs.values())) == len(slugs)
    assert not (set(slugs.values()) & set(build_hospital_pages.STATE_SLUGS.values()))


def test_every_ranked_hospital_and_state_has_html_md_and_sitemap(ranked_index) -> None:
    sitemap = (WEB / "sitemap.xml").read_text()
    locs = set(re.findall(r"<loc>https://troveproject\.com(/[^<]*)</loc>", sitemap))

    slugs = build_hospital_pages.assign_hospital_slugs(ranked_index["rows"])
    for r in ranked_index["rows"]:
        slug = slugs[r["ein"]]
        d = WEB / "hospitals" / slug
        assert (d / "index.html").exists(), slug
        assert (d / "index.md").exists(), slug
        assert f"/hospitals/{slug}/" in locs

    for sslug in build_hospital_pages.STATE_SLUGS.values():
        d = WEB / "hospitals" / sslug
        assert (d / "index.html").exists(), sslug
        assert (d / "index.md").exists(), sslug
        assert f"/hospitals/{sslug}/" in locs


def test_yale_page_carries_verified_anchor_figures() -> None:
    html = (WEB / "hospitals" / "yale-new-haven-hospital" / "index.html").read_text()
    md = (WEB / "hospitals" / "yale-new-haven-hospital" / "index.md").read_text()
    for text in (html, md):
        assert "$113,100,512" in text
        assert "$35,568,680" in text
        assert "−$71,469,000" in text
        assert "06-0646652" in text
        assert "070022" in text
        assert "projects.propublica.org/nonprofits/organizations/60646652" in text


def test_hospitals_hub_has_static_top25_and_state_links() -> None:
    page = (WEB / "hospitals" / "index.html").read_text()
    board = page.split("<!-- hospitals-static-board:start -->")[1].split(
        "<!-- hospitals-static-board:end -->"
    )[0]
    assert board.count("<tr ") == 25
    assert 'href="/hospitals/yale-new-haven-hospital/"' in board

    states_block = page.split("<!-- hospitals-state-links:start -->")[1].split(
        "<!-- hospitals-state-links:end -->"
    )[0]
    assert states_block.count('href="/hospitals/') == 51
