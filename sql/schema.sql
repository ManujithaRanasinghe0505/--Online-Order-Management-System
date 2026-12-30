CREATE TABLE IF NOT EXISTS categories (
 category_id SERIAL PRIMARY KEY,
 category_name VARCHAR(150) NOT NULL,
 description TEXT,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
 product_id SERIAL PRIMARY KEY,
 product_name VARCHAR(200) NOT NULL,
 description TEXT,
 price NUMERIC(10,2) NOT NULL CHECK(price > 0),
 stock_quantity INTEGER NOT NULL CHECK(stock_quantity >= 0),
 category_id INTEGER REFERENCES categories(category_id),
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS customers (
 customer_id SERIAL PRIMARY KEY,
 full_name VARCHAR(200) NOT NULL,
 email VARCHAR(255) NOT NULL UNIQUE,
 contact_number VARCHAR(30) NOT NULL,
 delivery_address TEXT NOT NULL,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS orders (
 order_id SERIAL PRIMARY KEY,
 customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
 order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 total_amount NUMERIC(12,2) NOT NULL,
 order_status VARCHAR(20) NOT NULL DEFAULT 'Pending'
 CHECK(order_status IN ('Pending','Confirmed','Processing','Shipped','Delivered','Cancelled'))
);

CREATE TABLE IF NOT EXISTS order_items (
 order_item_id SERIAL PRIMARY KEY,
 order_id INTEGER NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
 product_id INTEGER NOT NULL REFERENCES products(product_id),
 quantity INTEGER NOT NULL CHECK(quantity > 0),
 unit_price NUMERIC(10,2) NOT NULL,
 subtotal NUMERIC(12,2) NOT NULL
);
