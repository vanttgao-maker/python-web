-- Database eshop theo sơ đồ bài trước.
-- Chạy file này trong MySQL Workbench / phpMyAdmin / MySQL CLI trước khi chạy main.py.

CREATE DATABASE IF NOT EXISTS eshop
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE eshop;

CREATE TABLE IF NOT EXISTS users (
    id INT(11) NOT NULL AUTO_INCREMENT,
    email VARCHAR(50) NOT NULL,
    password VARCHAR(45) NOT NULL,
    role VARCHAR(45) NOT NULL DEFAULT 'customer',
    PRIMARY KEY (id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS categories (
    id INT(11) NOT NULL AUTO_INCREMENT,
    name VARCHAR(128) NOT NULL,
    thumbnail VARCHAR(1024) NULL,
    PRIMARY KEY (id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS products (
    id INT(11) NOT NULL AUTO_INCREMENT,
    name VARCHAR(128) NOT NULL,
    description TEXT NULL,
    price DECIMAL(10,0) NOT NULL DEFAULT 0,
    quantity INT(11) NOT NULL DEFAULT 0,
    view INT(11) NOT NULL DEFAULT 0,
    category_id INT(11) NULL,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    CONSTRAINT fk_products_category
        FOREIGN KEY (category_id) REFERENCES categories(id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS orders (
    id INT(11) NOT NULL AUTO_INCREMENT,
    code VARCHAR(1028) NOT NULL,
    status VARCHAR(1028) NOT NULL DEFAULT 'pending',
    user_id INT(11) NULL,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    CONSTRAINT fk_orders_user
        FOREIGN KEY (user_id) REFERENCES users(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS order_items (
    id INT(11) NOT NULL AUTO_INCREMENT,
    quantity INT(11) NOT NULL DEFAULT 1,
    price DECIMAL(10,0) NOT NULL DEFAULT 0,
    order_id INT(11) NULL,
    product_id INT(11) NULL,
    PRIMARY KEY (id),
    CONSTRAINT fk_order_items_order
        FOREIGN KEY (order_id) REFERENCES orders(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT fk_order_items_product
        FOREIGN KEY (product_id) REFERENCES products(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
) ENGINE=InnoDB;
