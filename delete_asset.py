import sqlite3
import os
import sys
import database

def get_symbols_summary():
    """Queries the database for all symbols and their candle counts."""
    if not os.path.exists(database.DB_PATH):
        return []
    
    conn = database.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT symbol, COUNT(*) as candle_count 
        FROM candles 
        GROUP BY symbol 
        ORDER BY symbol ASC
    """)
    rows = cursor.fetchall()
    conn.close()
    return [(row["symbol"], row["candle_count"]) for row in rows]

def delete_candles_by_symbol(symbol):
    """Deletes all candles for a specific symbol."""
    conn = database.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candles WHERE symbol = ?", (symbol,))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    return deleted

def delete_all_candles():
    """Deletes all candles for all symbols."""
    conn = database.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candles")
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    return deleted

def main():
    print("=" * 60)
    print(" 🗑️   POCKETOPTION API DATABASE CANDLE PURGE TOOL")
    print("=" * 60)
    
    symbols_info = get_symbols_summary()
    
    if not symbols_info:
        print(f"\n[-] Database is empty or {os.path.basename(database.DB_PATH)} does not exist.")
        input("\nPress Enter to exit...")
        sys.exit(0)
        
    print(f"\nFound {len(symbols_info)} asset pair(s) in database:\n")
    
    for idx, (sym, count) in enumerate(symbols_info, 1):
        print(f"  [{idx:>2}] {sym:<20} : {count:,} candles")
        
    print("\n  [ ALL ] Delete ALL pairs data (Complete Database Purge)")
    print("  [  Q  ] Quit without deleting\n")
    
    choice = input("Enter pair number or symbol name to delete: ").strip()
    
    if choice.upper() == "Q" or not choice:
        print("\n[*] Operation cancelled. No data was deleted.")
        sys.exit(0)
        
    target_symbol = None
    
    if choice.upper() == "ALL":
        confirm = input("\n⚠️ ARE YOU SURE you want to delete ALL candle data for ALL pairs? (y/N): ").strip()
        if confirm.lower() == "y":
            deleted = delete_all_candles()
            print(f"\n[+] SUCCESS: Deleted {deleted:,} total candles from database!")
        else:
            print("\n[*] Operation cancelled.")
        sys.exit(0)
        
    if choice.isdigit():
        idx_val = int(choice)
        if 1 <= idx_val <= len(symbols_info):
            target_symbol = symbols_info[idx_val - 1][0]
    else:
        # User typed symbol name directly
        for sym, _ in symbols_info:
            if sym.lower() == choice.lower():
                target_symbol = sym
                break
                
    if not target_symbol:
        print("\n[-] Invalid choice or symbol not found.")
        sys.exit(1)
        
    confirm = input(f"\n⚠️ Are you sure you want to delete all data for '{target_symbol}'? (y/N): ").strip()
    if confirm.lower() == "y":
        deleted = delete_candles_by_symbol(target_symbol)
        print(f"\n[+] SUCCESS: Deleted {deleted:,} candles for '{target_symbol}' from database!")
    else:
        print("\n[*] Operation cancelled. No data was deleted.")

if __name__ == "__main__":
    main()
