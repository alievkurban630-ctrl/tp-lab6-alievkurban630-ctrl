package main

// Address — адрес.
type Address struct {
	City   string
	Street string
	House  string
}

// Product — товар.
type Product struct {
	Name      string
	Price     float64
	Warehouse Address
}