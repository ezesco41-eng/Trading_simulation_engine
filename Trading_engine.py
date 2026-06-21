# =====================================================================
# FILE: trading_engine.py
# DESCRIPTION: Professional Stock & Asset Trading Simulation Engine
# =====================================================================

from datetime import datetime

class TradingEngine:
    def __init__(self):
        # Initial User Account Settings
        self.balance = 100000.00
        
        # Market Data: Name -> {"price": float, "quantity": int}
        self.market = {
            "GOLD": {"price": 200.0, "quantity": 500},
            "OIL": {"price": 50.0, "quantity": 1000},
            "APPLE": {"price": 150.0, "quantity": 300},
            "TESLA": {"price": 300.0, "quantity": 200},
            "BITCOIN": {"price": 65000.0, "quantity": 25}
        }
        
        # Portfolio Management: Name -> {"quantity": int, "avg_price": float}
        self.portfolio = {}
        
        # Transaction History Ledger: list of dicts
        self.history = []

    def view_market(self):
        print("\n=================== CURRENT ASSET MARKET ===================")
        print(f"{'Asset Name':<15} | {'Current Price':<15} | {'Available Inventory':<20}")
        print("-" * 58)
        for asset, data in self.market.items():
            print(f"{asset:<15} | ${data['price']:<14.2f} | {data['quantity']:<20}")
        print("=============================================================")

    def buy_asset(self):
        print("\n--- BUY ORDER INTERFACE ---")
        asset = input("Enter asset name to buy (e.g., TESLA): ").strip().upper()
        
        # Validation 1: Does asset exist?
        if asset not in self.market:
            print("Transaction Rejected: Asset does not exist in this market.")
            return

        try:
            quantity = int(input(f"Enter quantity of {asset} to purchase: "))
            # Validation 2: Positive quantity checking
            if quantity <= 0:
                print("Transaction Rejected: Quantity must be greater than zero.")
                return
            
            # Validation 3: Market inventory availability
            if quantity > self.market[asset]["quantity"]:
                print(f"Transaction Rejected: Insufficient market supply. Only {self.market[asset]['quantity']} available.")
                return

            # Cost Calculation
            price = self.market[asset]["price"]
            total_cost = quantity * price

            # Validation 4: Solvency/Affordability check
            if total_cost > self.balance:
                print(f"Transaction Rejected: Insufficient cash balance.")
                print(f"Required: ${total_cost:,.2f} | Available: ${self.balance:,.2f}")
                return

            # Execute Order: Deduct funds and market inventory
            self.balance -= total_cost
            self.market[asset]["quantity"] -= quantity

            # Update User Portfolio Metrics
            if asset in self.portfolio:
                old_qty = self.portfolio[asset]["quantity"]
                old_avg = self.portfolio[asset]["avg_price"]
                # Calculate new weighted average buy price
                new_qty = old_qty + quantity
                new_avg = ((old_qty * old_avg) + total_cost) / new_qty
                
                self.portfolio[asset]["quantity"] = new_qty
                self.portfolio[asset]["avg_price"] = new_avg
            else:
                self.portfolio[asset] = {"quantity": quantity, "avg_price": price}

            # Record to Ledger Ledger
            self._log_transaction("BUY", asset, quantity, price)
            print(f"Success! Bought {quantity} units of {asset} at ${price:,.2f} each.")

        except ValueError:
            print("Transaction Rejected: Invalid entry. Quantity must be a whole number.")

    def sell_asset(self):
        print("\n--- SELL ORDER INTERFACE ---")
        asset = input("Enter asset name to sell: ").strip().upper()

        # Validation 1: Does the user own this asset?
        if asset not in self.portfolio or self.portfolio[asset]["quantity"] <= 0:
            print("Transaction Rejected: You do not own any shares of this asset.")
            return

        try:
            quantity = int(input(f"Enter quantity of {asset} to sell: "))
            # Validation 2: Positive value check
            if quantity <= 0:
                print("Transaction Rejected: Quantity must be greater than zero.")
                return

            owned_quantity = self.portfolio[asset]["quantity"]
            # Validation 3: Does user own enough quantity?
            if quantity > owned_quantity:
                print(f"Transaction Rejected: Insufficient portfolio holdings. You only own {owned_quantity} units.")
                return

            # Revenue Generation Calculation
            price = self.market[asset]["price"]
            total_revenue = quantity * price

            # Execute Order: Add funds and return stock inventory to market
            self.balance += total_revenue
            self.market[asset]["quantity"] += quantity
            self.portfolio[asset]["quantity"] -= quantity

            # Wipe out asset key if completely sold off
            if self.portfolio[asset]["quantity"] == 0:
                del self.portfolio[asset]

            # Record to Ledger
            self._log_transaction("SELL", asset, quantity, price)
            print(f"Success! Sold {quantity} units of {asset} at ${price:,.2f} each.")

        except ValueError:
            print("Transaction Rejected: Invalid entry. Quantity must be a whole number.")

    def view_portfolio(self):
        print("\n=================================== YOUR PORTFOLIO ===================================")
        print(f"Available Cash Balance: ${self.balance:,.2f}\n")
        
        if not self.portfolio:
            print("No active assets held in your portfolio.")
            print("=======================================================================================")
            return

        print(f"{'Asset':<10} | {'Owned Qty':<12} | {'Avg Buy Price':<15} | {'Current Price':<15} | {'Profit/Loss':<15}")
        print("-" * 78)
        
        total_portfolio_value = self.balance
        
        for asset, data in self.portfolio.items():
            qty = data["quantity"]
            avg_price = data["avg_price"]
            current_price = self.market[asset]["price"]
            
            # Formula: Quantity * (Current Price - Average Price)
            pnl = qty * (current_price - avg_price)
            total_portfolio_value += (qty * current_price)
            
            pnl_str = f"${pnl:+,.2f}"
            print(f"{asset:<10} | {qty:<12} | ${avg_price:<14.2f} | ${current_price:<14.2f} | {pnl_str:<15}")
            
        print("-" * 78)
        print(f"Total Net Portfolio Worth (Cash + Assets): ${total_portfolio_value:,.2f}")
        print("=======================================================================================")

    def view_history(self):
        print("\n============================= TRANSACTION LOG LEDGER =============================")
        if not self.history:
            print("No transactions executed in this session yet.")
            print("===================================================================================")
            return

        print(f"{'Timestamp':<20} | {'Action':<8} | {'Asset':<10} | {'Quantity':<10} | {'Execution Price':<15}")
        print("-" * 75)
        for record in self.history:
            print(f"{record['date']} | {record['action']:<8} | {record['asset']:<10} | {record['quantity']:<10} | ${record['price']:<14.2f}")
        print("===================================================================================")

    def _log_transaction(self, action, asset, quantity, price):
        """Internal helper to stamp entries with real-time analytics."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append({
            "date": timestamp,
            "action": action,
            "asset": asset,
            "quantity": quantity,
            "price": price
        })


def main():
    engine = TradingEngine()
    
    while True:
        print("\n====================================")
        print("    VIRTUAL TRADING SIMULATION ENGINE")