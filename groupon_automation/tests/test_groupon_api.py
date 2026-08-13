import requests


def test_groupon_public_homepage_status_code():
    url = "https://www.groupon.com/local/san-diego"
    response = requests.get(url, timeout=10)

    assert response.status_code == 200
    assert "groupon" in response.text.lower()
