import requests
import cloudscraper


def get_buildings():
    scraper = cloudscraper.create_scraper()


    response = scraper.get("https://apiv4.dineoncampus.com/sites/5751fd2590975b60e0489204/locations-public?for_map=true")

    return response.json().get("buildings")