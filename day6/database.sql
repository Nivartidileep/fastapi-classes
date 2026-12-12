use ecommerce_shop;

CREATE TABLE IF NOT EXISTS products (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    price DECIMAL(10,2) NOT NULL,
    description TEXT,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
show tables;
DESCRIBE products;
select * from products;
show TABLES;

create table categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(64) NOT NULL UNIQUE
) ENGINE = InnoDB;
desc categories;
Alter TABLE products Add COLUMN category_id INT NULL,
ADD CONSTRAINT fk_products_category
FOREIGN KEY(category_id) REFERENCES categories(id);
select * from products;

INSERT into categories(name) 
VALUES("Electronics"),
("Accessories"),("Home Office");
select * from categories;
select id,name from categories ORDER BY id;


