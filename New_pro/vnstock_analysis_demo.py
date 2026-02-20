import os
import sys
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dotenv import load_dotenv

# Load API key specifically from the User_ folder
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'User_', '.env'))
from vnstock import Quote

# Ensure Windows print compatibility
if hasattr(sys.stdout, 'reconfigure'):
    getattr(sys.stdout, 'reconfigure')(encoding='utf-8')

def calculate_sma(df, column='close', period=20):
    """Calculate Simple Moving Average."""
    return df[column].rolling(window=period).mean()

def calculate_rsi(df, column='close', period=14):
    """Calculate Relative Strength Index."""
    delta = df[column].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def visualize_stock_data(symbol="FPT", start_date="2023-01-01", end_date="2024-03-01"):
    print(f"=== Phân tích kỹ thuật cổ phiếu {symbol} ===")
    
    # Lấy API Key từ biến môi trường của môi trường User_
    api_key = os.getenv("VNSTOCK_API_KEY")
    key_status = "Đang sử dụng API VIP" if api_key else "Đang sử dụng API miễn phí"
    print(f"[{key_status}]")
    
    # 1. Fetch Data
    print(f"1. Đang tải dữ liệu từ {start_date} đến {end_date}...")
    quote = Quote(source="kbs", symbol=symbol)
    df = quote.history(start=start_date, end=end_date, interval="1D", api_key=api_key)
    
    if df is None or len(df) == 0:
        print("Không tìm thấy dữ liệu. Kiểm tra lại ngày, mã cổ phiếu, hoặc API Key.")
        return
        
    print(f"   => Đã tải {len(df)} dòng dữ liệu.")
    
    # 2. Calculate Indicators
    print("2. Đang tính toán các chỉ số kỹ thuật (SMA20, RSI)...")
    df['SMA_20'] = calculate_sma(df, 'close', 20)
    df['RSI'] = calculate_rsi(df, 'close', 14)
    
    # 3. Create Interactive Chart with Plotly
    print("3. Đang tạo biểu đồ trực quan (sẽ tự động mở trên trình duyệt)...")
    
    # Create subplots: 2 rows (Price/SMA, RSI), shared x-axis
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                        row_heights=[0.7, 0.3],
                        vertical_spacing=0.03,
                        subplot_titles=(f'Lịch sử Giá & SMA 20 - {symbol}', 'Chỉ số RSI (14)'))

    # Row 1: Candlestick chart
    fig.add_trace(go.Candlestick(x=df['time'],
                                 open=df['open'],
                                 high=df['high'],
                                 low=df['low'],
                                 close=df['close'],
                                 name='Candlestick'), row=1, col=1)

    # Row 1: Trailing SMA
    fig.add_trace(go.Scatter(x=df['time'], y=df['SMA_20'], 
                             line={'color': 'orange', 'width': 2}, 
                             name='SMA 20'), row=1, col=1)

    # Row 2: RSI
    fig.add_trace(go.Scatter(x=df['time'], y=df['RSI'], 
                             line={'color': 'purple', 'width': 2}, 
                             name='RSI'), row=2, col=1)
                             
    # Add overbought/oversold lines to the RSI plot
    fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
    fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)

    # Clean up layout
    fig.update_layout(
        title=f"Phân tích Kỹ thuật Cổ phiếu {symbol}",
        xaxis_rangeslider_visible=False,
        height=800,
        template="plotly_dark"
    )

    # Save to a dynamic HTML file and show it
    output_file = f"{symbol}_analysis.html"
    fig.write_html(output_file)
    print(f"   => Biểu đồ đã lưu tại file mở rộng: {output_file}")
    
    # Optional: Can automatically open browser in most environments
    import webbrowser
    webbrowser.open(output_file)

if __name__ == "__main__":
    visualize_stock_data(symbol="FPT")  # Demo with FPT stock
