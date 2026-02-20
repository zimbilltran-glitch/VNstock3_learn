import os
import sys
import pandas as pd
from vnstock import Quote, Company

# Fix Windows console encoding for Unicode/Vietnamese characters
if hasattr(sys.stdout, 'reconfigure'):
    getattr(sys.stdout, 'reconfigure')(encoding='utf-8')

def check_environment():
    print("=== Vnstock Vibe Coding Environment Check ===")

    try:
        # 1. Test Quote API (Free version)
        print("\n[1/2] Testing Quote API (fetching VCB history)...")
        quote = Quote(source="kbs", symbol="VCB")
        df_quote = quote.history(start="2024-01-01", end="2024-01-10", interval="1D")
        print(f"Success! Retrieved {len(df_quote)} records.")
        print(df_quote.head(2))

        # 2. Test Company API
        print("\n[2/2] Testing Company API (fetching VCB overview)...")
        company = Company(source="kbs", symbol="VCB")
        overview = company.overview()
        print("Success! Company Overview:")
        print(overview)

        print("\n✅ Vibe coding environment is ready!")
        print("💡 Note: If you have a sponsored tier, you can switch to `vnstock_data` and set your API_KEY in a `.env` file.")

    except Exception as e:
        print(f"\n❌ Error during environment check: {e}")

if __name__ == "__main__":
    check_environment()
