import cloudscraper


def get_locations(buildingId):
    scraper = cloudscraper.create_scraper()

    response = scraper.get(f"https://apiv4.dineoncampus.com/sites/{buildingId}/locations-public?for_map=true")

    return response.json().get("buildings")