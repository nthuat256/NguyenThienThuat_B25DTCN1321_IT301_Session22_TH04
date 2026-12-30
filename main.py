"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """Có sẵn. In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def print_trip(distance, tier, cost):
    """Dùng chung cách hiển thị cho một hoặc nhiều chuyến."""
    print(f"{show_km(distance)} | bậc {tier + 1} | {money(cost)}")


def select_car():
    print("4. Xe 4 chỗ")
    print("7. Xe 7 chỗ")
    car = check_car(input("Chọn loại xe (4/7): "))
    print(f"Đang tính cho xe {car} chỗ")
    return car


def calculate_one(car):
    distance = parse_km(input("Quãng đường (km): "))
    print_trip(distance, tier_of(distance), fare(car, distance))


def calculate_many(car):
    # Chỉ hiển thị khi tất cả chuyến đã hợp lệ.
    trips = many_trips(car, input("Nhập các chuyến (cách nhau bằng dấu ;): "))
    total = 0
    for distance, tier, cost in trips:
        print_trip(distance, tier, cost)
        total += cost
    print(f"Tổng {len(trips)} chuyến: {money(total)}")


def main():
    car = "4"
    while True:
        show_menu(car)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            match choice:
                case "1":
                    show_table(car)
                case "2":
                    car = select_car()
                case "3":
                    calculate_one(car)
                case "4":
                    calculate_many(car)
                case "5":
                    print("Tạm biệt!")
                    return
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
