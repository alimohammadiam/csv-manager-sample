import csv

sales_data = {}
with open("sales.csv", "r",encoding="utf-8-sig", errors="replace") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["Product"]
        quantity = int(row["Quantity"])
        price = int(row["Price"])
        total = quantity * price

        if product in sales_data:
            sales_data[product] += total
        else:
            sales_data[product] = total


with open("sales_summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Product", "TotalSales"])
    for product, total_sales in sales_data.items():
        writer.writerow([product, total_sales])


best_product = max(sales_data, key=sales_data.get)
print(f"📌 محصول پرفروش: {best_product} با فروش {sales_data[best_product]}")
