# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import duckdb
import os 
class BookscraperPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)

        for field in adapter.field_names():
            if field != 'description' and adapter.get(field):
                adapter[field] = adapter[field].strip()

        for field in ['category', 'product_type']:
            adapter[field] = adapter[field].lower()

        for field in ['price', 'price_excl_tax', 'price_incl_tax', 'tax']:
            adapter[field] = float(adapter[field].replace('£', ''))

        adapter['availability'] = int(adapter['availability'].split('(')[1].split(' ')[0])

        adapter['num_reviews'] = int(adapter['num_reviews'])

        stars = {'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}
        adapter['stars'] = stars[adapter['stars'].lower()]

        return item
    
class SavetoDuckDBPipeline:
    def open_spider(self, spider):
        output_dir = '/app/output' if os.path.isdir('/app/output') else '.'
        db_path = os.path.join(output_dir, 'books.duckdb')
        self.conn = duckdb.connect('books.duckdb')
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                url VARCHAR,
                title VARCHAR,
                upc VARCHAR,
                product_type VARCHAR,
                price_excl_tax DOUBLE,
                price_incl_tax DOUBLE,
                tax DOUBLE,
                availability INTEGER,
                num_reviews INTEGER,
                stars INTEGER,
                category VARCHAR,
                description VARCHAR,
                price DOUBLE
            )
        """)

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        self.conn.execute("""
            INSERT INTO books (
                url, title, upc, product_type, price_excl_tax, price_incl_tax,
                tax, availability, num_reviews, stars, category, description, price
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            adapter.get('url'),
            adapter.get('title'),
            adapter.get('upc'),
            adapter.get('product_type'),
            adapter.get('price_excl_tax'),
            adapter.get('price_incl_tax'),
            adapter.get('tax'),
            adapter.get('availability'),
            adapter.get('num_reviews'),
            adapter.get('stars'),
            adapter.get('category'),
            adapter.get('description'),
            adapter.get('price'),
        ])
        return item

    def close_spider(self, spider):
        self.conn.close()