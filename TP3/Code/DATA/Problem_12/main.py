# Group 6 · Problem 12. Your Own Module
# Topics: modules, functions, import, `__name__`== "`__main__`", groupby

from pathlib import Path
import sales_utils as su

DATA = Path(__file__).parent

sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller:", su.best_seller(sales))


