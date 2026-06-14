# Phân tích lỗi
# Câu 1: Vì sao xảy ra ZeroDivisionError
# ShowMaker có:
# ("ShowMaker", "15", "0", "10")
# Sau khi ép kiểu:
# (15 + 10) / 0
# Chia cho 0 không hợp lệ nên Python báo:
# ZeroDivisionError: division by zero
# Và chương trình bị dừng
# Câu 2: Nếu bỏ ShowMaker thì Chovy lỗi gì
# Dữ liệu: ("Chovy", "12", "ba", "5")
# Khi thực hiện: int("ba")
# Python không thể chuyển "ba" thành số nguyên nên báo: ValueError
# Câu 3: Đổi tên biến theo Clean Code
# Cũ	Mới
# ds	player_stats
# x	    player
# n	    name
# k	    kills
# d	    deaths
# a	    assists
# Câu 4: Lợi ích tách hàm calculate_kda()
# Tránh lặp code (DRY)
# Dễ bảo trì khi thay đổi công thức
# Dễ kiểm thử
# # Tái sử dụng ở nhiều nơi

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats  = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

# Hàm xử lý dồn cục, đặt tên biến kém
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats:
        name, kills, deaths, assists = player
        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
# Chạy hệ thống
process_player_stats(player_stats)