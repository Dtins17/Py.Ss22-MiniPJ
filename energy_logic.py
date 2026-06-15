import logging


def find_device(devices, device_id):
    for device in devices:
        if device["id"].upper() == device_id.upper():
            return device
    return None


def show_devices(devices):
    if not devices:
        print("Hệ thống hiện chưa có thiết bị nào.")
        return

    print("-" * 80)
    print(
        f"{'ID':<10}"
        f"{'Location':<25}"
        f"{'Old Index':<15}"
        f"{'New Index':<15}"
        f"{'Status':<15}"
    )
    print("-" * 80)

    for device in devices:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )


def input_non_negative_number(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Giá trị phải >= 0")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
        else:
            break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(f"Updated indices for device {device_id}")

    print("Cập nhật chỉ số thành công!")


def activate_overload(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            f"Device {device_id} exceeded 5000 kWh. Status changed to Overload."
        )

        print("Kích hoạt cảnh báo quá tải thành công!")
    else:
        print("Thiết bị chưa vượt ngưỡng quá tải.")


def calculate_energy_financials(devices):
    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"] - device["old_index"]
        )

    total_cost = total_consumption * 3000

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    final_cost = total_cost * (1 - discount_percent / 100)

    return (
        total_consumption,
        discount_percent,
        final_cost
    )