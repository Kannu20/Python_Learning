import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from exceptions import InsufficientStock, RestaurantError
from main import demo_restaurant
from models.inventory import InventoryItem


class RestaurantTests(unittest.TestCase):
    def setUp(self):
        self.shop = demo_restaurant()
        self.stock = self.shop.inventory
        self.customer = self.shop.register_customer("Meera", "01001")
        self.order = self.shop.create_order(self.customer.customer_id)

    def test_stock_validation_and_duplicate_id(self):
        with self.assertRaises(RestaurantError):
            InventoryItem(4, "Milk", -1, "L", 50, 1)
        bun = self.stock.find_item(1)
        for action in [lambda: self.stock.add_item(bun), lambda: self.stock.restock(1, -1),
                       lambda: bun.reduce_stock(51)]:
            with self.assertRaises(RestaurantError):
                action()
        self.assertEqual(bun.quantity, 50)

    def test_restock_clears_low_stock_alert(self):
        milk = InventoryItem(4, "Milk", 5, "L", 50, 5)
        self.stock.add_item(milk)
        self.assertEqual(self.stock.low_stock_alert(), [milk])
        self.stock.restock(4, 2)
        self.assertEqual(milk.quantity, 7)
        self.assertEqual(self.stock.low_stock_alert(), [])

    def test_empty_and_cancelled_order(self):
        with self.assertRaises(RestaurantError):
            self.shop.checkout(1, "cash")
        self.shop.add_to_order(1, 1, 2)
        self.order.cancel()
        with self.assertRaises(RestaurantError):
            self.shop.add_to_order(1, 1, 1)
        with self.assertRaises(RestaurantError):
            self.shop.checkout(1, "cash")
        self.assertEqual(self.order.status, "CANCELLED")

    def test_shared_ingredient_shortage_is_atomic(self):
        extra = self.shop.add_dish("Cheese plate", 80, "Sides", {3: 23})
        self.shop.add_to_order(1, 1, 3)
        self.shop.add_to_order(1, extra.item_id, 1)
        with self.assertRaises(InsufficientStock):
            self.shop.checkout(1, "UPI")
        self.assertEqual([i.quantity for i in self.stock.inventory_items.values()], [50, 40, 25])
        self.assertEqual(self.order.status, "OPEN")

    def test_repeated_portions_stock_and_invoice(self):
        self.shop.add_to_order(1, 1, 4)
        self.shop.add_to_order(1, 1, 1)
        bill = self.shop.checkout(1, "card")
        self.assertEqual(bill.calculate_discount(), 50)
        self.assertEqual(bill.calculate_tax(), Decimal("22.50"))
        self.assertEqual(bill.calculate_final_amount(), 472)
        self.assertIn("Cheese burger x 5", bill.display_bill())
        self.assertEqual([i.quantity for i in self.stock.inventory_items.values()], [45, 35, 20])
        for action in [lambda: self.shop.checkout(1, "card"), self.order.cancel,
                       lambda: self.shop.add_to_order(1, 1, 1)]:
            with self.assertRaises(RestaurantError):
                action()

    def test_small_order_and_invalid_payment(self):
        self.shop.add_to_order(1, 1, 1)
        with self.assertRaises(RestaurantError):
            self.shop.checkout(1, "credit later")
        quote = self.shop.quote(1, "cash")
        self.assertEqual(quote.calculate_discount(), 0)
        self.assertEqual(quote.calculate_final_amount(), 105)
        self.assertEqual(self.stock.find_item(1).quantity, 50)

    def test_search(self):
        self.assertEqual(self.shop.search_customers("010"), [self.customer])
        self.assertEqual(self.shop.search_menu("BURGER"), [self.shop.menu[1]])

    def test_console_payment(self):
        commands = ["4", "1", "Meera", "01001", "0", "2", "1", "1", "3", "1", "1", "5",
                    "6", "1", "upi", "n", "6", "1", "upi", "y", "0", "3", "1", "0", "0"]
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, "main.py"], cwd=root, text=True,
                                input="\n".join(commands) + "\n", capture_output=True,
                                check=True, timeout=10)
        self.assertNotIn("Could not complete", result.stdout)
        self.assertIn("Order remains open", result.stdout)
        self.assertIn("Amount due: Rs 472\n", result.stdout)
        self.assertIn("Total      Rs 472 | UPI", result.stdout)
        self.assertEqual(result.stdout.count("Invoice 1 | Order 1 | Meera"), 1)
        self.assertIn("Bun | 45 pcs", result.stdout)
