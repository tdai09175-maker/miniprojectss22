import logging
import unittest


def show_devices(devices):
    if not devices:
        print("\nHỆ THỐNG CHƯA CÓ THIẾT BỊ NÀO!\n")
        logging.info("Danh sách thiết bị trống")
        return

    print(
        f"\n{'ID':<10}{'LOCATION':<25}"
        f"{'OLD INDEX':<15}{'NEW INDEX':<15}{'STATUS':<15}"
    )

    for device in devices:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )

    logging.info("Hiển thị danh sách thiết bị thành công")


def find_device(devices, device_id):
    for device in devices:
        if device["id"].lower() == device_id.lower():
            return device
    return None


def input_non_negative_number(message):
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Giá trị phải >= 0")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device(devices, device_id)

    if not device:
        print("ERR-E01: Không tìm thấy thiết bị!")
        logging.error("Không tìm thấy thiết bị %s", device_id)
        return

    while True:
        old_index = input_non_negative_number(
            "Nhập chỉ số cũ: "
        )

        new_index = input_non_negative_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            print(
                "ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ!"
            )
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    print("Cập nhật thành công!")
    logging.info("Cập nhật thiết bị %s", device_id)


def activate_overload_warning(devices):
    device_id = input(
        "Nhập mã thiết bị cần kiểm tra: "
    ).strip()

    device = find_device(devices, device_id)

    if not device:
        print("ERR-E01: Không tìm thấy thiết bị!")
        logging.error("Không tìm thấy thiết bị %s", device_id)
        return

    if device["status"] == "Overload":
        print(
            "ERR-E04: Thiết bị đã ở trạng thái Overload!"
        )
        return

    consumption = (
        device["new_index"] -
        device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        print(
            "Kích hoạt cảnh báo quá tải thành công!"
        )

        logging.warning(
            "Thiết bị %s quá tải (%s kWh)",
            device_id,
            consumption
        )
    else:
        print(
            "Thiết bị chưa vượt ngưỡng quá tải."
        )


def calculate_energy_financials(devices):
    total_energy = 0

    for device in devices:
        total_energy += (
            device["new_index"] -
            device["old_index"]
        )

    total_cost = total_energy * 3000

    discount = 0

    if total_energy >= 50000:
        discount = 3

    final_cost = (
        total_cost -
        total_cost * discount / 100
    )

    return (
        total_energy,
        discount,
        final_cost
    )


def show_financial_report(devices):
    total_energy, discount, final_cost = (
        calculate_energy_financials(devices)
    )

    print("\n===== BÁO CÁO =====")
    print(f"Tổng điện tiêu thụ: {total_energy:,} kWh")
    print(f"Chiết khấu: {discount}%")
    print(
        f"Tổng tiền sau giảm: {final_cost:,.0f} VND"
    )

    logging.info("Tính chi phí thành công")


class TestEnergyFinancials(unittest.TestCase):

    def test_under_threshold(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 10000,
                "status": "Normal"
            }
        ]

        self.assertEqual(
            calculate_energy_financials(devices),
            (10000, 0, 30000000)
        )

    def test_equal_threshold(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 50000,
                "status": "Normal"
            }
        ]

        self.assertEqual(
            calculate_energy_financials(devices),
            (50000, 3, 145500000)
        )

    def test_above_threshold(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 60000,
                "status": "Normal"
            }
        ]

        self.assertEqual(
            calculate_energy_financials(devices),
            (60000, 3, 174600000)
        )


def main():
    logging.basicConfig(
        filename="energy_system.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        print("\n===== MENU =====")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo")
        print("4. Tính chi phí năng lượng")
        print("5. Thoát")

        try:
            choice = int(input("Chọn: "))

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_overload_warning(devices)

            elif choice == 4:
                show_financial_report(devices)

            elif choice == 5:
                print("Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ!"
                )

        except ValueError:
            print(
                "Vui lòng nhập số!"
            )


if __name__ == "__main__":
    main()