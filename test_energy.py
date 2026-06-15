from energy_logic import calculate_energy_financials


def test_under_discount_threshold():

    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 10000,
            "status": "Normal"
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (10000, 0, 30000000)


def test_exact_discount_threshold():

    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 50000,
            "status": "Normal"
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (50000, 3, 145500000)


def test_above_discount_threshold():

    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 60000,
            "status": "Normal"
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (60000, 3, 174600000)