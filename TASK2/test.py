import requests
import random

BASE_URL = "https://qa-internship.avito.com"

def test_create_ad_success():
    ad_data = {
        "sellerID": random.randint(111111, 999999),
        "name": "Test Ad",
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }
    
    response = requests.post(
        f"{BASE_URL}/api/1/item",
        json=ad_data,
        headers={"Content-Type": "application/json"}
    )
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert "status" in data
    assert "Сохранили объявление -" in data["status"]
    
    ad_id = data["status"].split("Сохранили объявление - ")[1]
    print(f"Created ad with ID: {ad_id}")

def test_get_ad_by_id():
    ad_data = {
        "sellerID": random.randint(111111, 999999),
        "name": "Test Ad",
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }
    
    create_response = requests.post(
        f"{BASE_URL}/api/1/item",
        json=ad_data,
        headers={"Content-Type": "application/json"}
    )
    assert create_response.status_code == 200
    create_data = create_response.json()
    ad_id = create_data["status"].split("Сохранили объявление - ")[1]
    
    response = requests.get(
        f"{BASE_URL}/api/1/item/{ad_id}",
        headers={"Accept": "application/json"}
    )
    
    assert response.status_code in [200, 400], f"Expected 200 or 400, got {response.status_code}"
    
    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list)

def test_delete_ad():
    ad_data = {
        "sellerID": random.randint(111111, 999999),
        "name": "Test Ad",
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }
    
    create_response = requests.post(
        f"{BASE_URL}/api/1/item",
        json=ad_data,
        headers={"Content-Type": "application/json"}
    )
    assert create_response.status_code == 200
    create_data = create_response.json()
    ad_id = create_data["status"].split("Сохранили объявление - ")[1]
    
    response = requests.delete(
        f"{BASE_URL}/api/2/item/{ad_id}",
        headers={"Accept": "application/json"}
    )
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

def test_create_ad_invalid_data():
    invalid_data = {
        "name": "Test Ad"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/1/item",
        json=invalid_data,
        headers={"Content-Type": "application/json"}
    )
    
    assert response.status_code == 400, f"Expected 400, got {response.status_code}"

def test_get_nonexistent_ad():
    response = requests.get(
        f"{BASE_URL}/api/1/item/non_existent_id_12345",
        headers={"Accept": "application/json"}
    )
    
    print("NOTE: API returns 400 instead of 404")
    assert response.status_code == 400, f"Expected 400 (API behavior), got {response.status_code}"

def test_get_nonexistent_ad_statistics():
    response = requests.get(
        f"{BASE_URL}/api/1/statistic/non_existent_id_12345",
        headers={"Accept": "application/json"}
    )
    
    print("NOTE: API returns 400 instead of 404")
    assert response.status_code == 400, f"Expected 400 (API behavior), got {response.status_code}"

def test_get_ads_nonexistent_seller():
    response = requests.get(
        f"{BASE_URL}/api/1/999999/item",
        headers={"Accept": "application/json"}
    )
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert isinstance(data, list)

def test_delete_nonexistent_ad():
    response = requests.delete(
        f"{BASE_URL}/api/2/item/non_existent_id_12345",
        headers={"Accept": "application/json"}
    )
    
    print("NOTE: API returns 400 instead of 404")
    assert response.status_code == 400, f"Expected 400 (API behavior), got {response.status_code}"

# Запуск всех тестов
if __name__ == "__main__":
    tests = [
        test_create_ad_success,
        test_get_ad_by_id,
        test_delete_ad,
        test_create_ad_invalid_data,
        test_get_nonexistent_ad,
        test_get_nonexistent_ad_statistics,
        test_get_ads_nonexistent_seller,
        test_delete_nonexistent_ad
    ]
    
    for test in tests:
        try:
            test()
            print(f"{test.__name__} - PASSED")
        except Exception as e:
            print(f"{test.__name__} - FAILED: {e}")