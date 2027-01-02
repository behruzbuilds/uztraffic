"""robots.txt / sitemap.xml are served by the API (no frontend build needed)."""

from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_robots_txt_is_served() -> None:
    response = client.get("/robots.txt")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/plain")
    assert "User-agent: *" in response.text
    assert "Disallow: /api/" in response.text
    assert "Disallow: /gps" in response.text
    assert "Disallow: /dashboard" in response.text
    assert "Sitemap: https://oqim.numbo.uz/sitemap.xml" in response.text


def test_sitemap_xml_is_served_with_real_routes_only() -> None:
    response = client.get("/sitemap.xml")
    assert response.status_code == 200
    assert "xml" in response.headers["content-type"]
    assert "<loc>https://oqim.numbo.uz/</loc>" in response.text
    assert "<loc>https://oqim.numbo.uz/dashboard</loc>" in response.text
    assert "<loc>https://oqim.numbo.uz/gps</loc>" in response.text
    for dead_route in ("/about", "/intersections", "/simulator"):
        assert f"oqim.numbo.uz{dead_route}<" not in response.text
