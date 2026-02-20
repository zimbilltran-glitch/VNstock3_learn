import os
import sys
import pandas as pd
from dotenv import load_dotenv
from vnstock import Quote, Listing

# Cấu hình UTF-8 mặc định cho Windows console
if hasattr(sys.stdout, 'reconfigure'):
    getattr(sys.stdout, 'reconfigure')(encoding='utf-8')

# Đọc API Key từ thư mục cấu hình do người dùng chỉ định
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'User_', '.env')
load_dotenv(dotenv_path=env_path)
api_key = os.getenv("VNSTOCK_API_KEY")

def fetch_vn30_ohlcv(start_date="2025-10-01", end_date="2026-02-17"):
    print("=== Tải Dữ Liệu OHLCV Nhóm VN30 ===")
    print(f"[{'Đang dùng API Key VIP' if api_key else 'Đang dùng API Key Miễn phí (Giới hạn tốc độ)'}]")
    print(f"Thời gian: {start_date} -> {end_date}\n")
    
    # Tạo thư mục chứa dữ liệu nếu chưa có
    output_dir = os.path.join(os.path.dirname(__file__), 'data', 'ohlcv')
    os.makedirs(output_dir, exist_ok=True)
    
    # Bước 1: Lấy danh sách mã chứng khoán trong rổ VN30
    print("[1/2] Lấy danh sách VN30 mới nhất...")
    try:
        listing = Listing(source="kbs")
        
        # Sửa lỗi gọi hàm: Listing SDK sử dụng symbols_by_group
        vn30_stocks = listing.symbols_by_group(group_name="VN30", to_df=True)
        
        if isinstance(vn30_stocks, pd.DataFrame):
            # Hàm to_df=True sẽ trả về cột 'symbol'
            symbols_list = vn30_stocks['symbol'].tolist()
        else:
            symbols_list = list(vn30_stocks)
        
        preview = symbols_list[0] if len(symbols_list) > 0 else "N/A"
        print(f"=> Tìm thấy {len(symbols_list)} mã cổ phiếu VN30 (Ví dụ: {preview})...\n")
    except Exception as e:
        print(f"Lỗi truy xuất danh sách VN30: {e}")
        return

    # Bước 2: Tải biểu đồ giá OHLCV từng mã và lưu ra thư mục data
    print("[2/2] Tự động tải biểu đồ lịch sử giá (OHLCV)...")
    success_count = 0
    
    for symbol in symbols_list:
        try:
            print(f"Đang tải {symbol} ...", end=" ")
            quote = Quote(source="kbs", symbol=symbol)
            df = quote.history(start=start_date, end=end_date, interval="1D", api_key=api_key)
            
            if df is not None and not df.empty:
                # Lưu file CSV OHLCV
                file_path = os.path.join(output_dir, f"{symbol}_OHLCV.csv")
                df.to_csv(file_path, index=False)
                print(f"✅ Hoàn tất ({len(df)} ngày)")
                success_count += 1
            else:
                print("⚠️ Trống!")
                
        except Exception as e:
            err_msg = str(e)
            if len(err_msg) > 50:
                print(f"❌ Lỗi: {err_msg}...")
            else:
                print(f"❌ Lỗi: {err_msg}")
    
    print(f"\n✅ Đã lưu {success_count}/{len(symbols_list)} files dữ liệu vào thư mục: New_pro/data/ohlcv/")

if __name__ == "__main__":
    # Chỉ định lấy thử dữ liệu OHLCV của năm 2024
    fetch_vn30_ohlcv(start_date="2025-10-01", end_date="2026-02-17")
