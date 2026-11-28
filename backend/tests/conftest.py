"""Pytest configuration and fixtures."""

import pytest
import tempfile
from pathlib import Path
from pypdf import PdfWriter


@pytest.fixture
def sample_pdf(tmp_path):
    """Create a simple test PDF."""
    pdf_path = tmp_path / "sample.pdf"
    writer = PdfWriter()

    # Add a few pages with text
    for i in range(3):
        page = writer.add_blank_page(width=612, height=792)
        # Note: pypdf doesn't easily add text, so we'll use a pre-existing PDF
        # For now, we'll skip this fixture and use a real PDF in data/

    writer.write(pdf_path)
    return str(pdf_path)


@pytest.fixture(scope="session")
def test_pdf_path():
    """Path to a test PDF in data directory."""
    path = Path("data/sample.pdf")
    if path.exists():
        return str(path)
    pytest.skip("Test PDF not found at data/sample.pdf")