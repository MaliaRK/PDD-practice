# Spec: Simple Shopping Cart (SDD practice)

## Summary
Simple, in-memory shopping cart implemented as pure functions. This spec defines behavior, acceptance criteria, data model, and the minimal API surface for unit testing.

## Intent
Provide deterministic, easy-to-test cart functions for small e-commerce flows:
- add/remove items
- update item quantity
- calculate total (in cents)

## Out of scope (non-goals)
- Persistence (DB) and authentication
- Discounts, taxes, shipping calculations
- UI / network layer

## Data model
CartItem {
  id: string       // unique product id
  name: string
  price_cents: integer >= 0
  quantity: integer >= 1
}

Cart: array of CartItem

## API surface (JS signatures)
- addItem(cart: Cart, item: {id, name, price_cents}): Cart
  - if item exists -> increment quantity by 1
  - if not -> add with quantity = 1
- removeItem(cart: Cart, itemId: string): Cart
  - remove item if exists; otherwise return cart unchanged
- updateQuantity(cart: Cart, itemId: string, quantity: number): Cart
  - if quantity <= 0 -> remove item
  - if quantity >= 1 -> set quantity
  - if item not found -> throw Error("Item not found")
- calculateTotal(cart: Cart): integer (total cents)
  - sum(price_cents * quantity)

## Acceptance Criteria (concrete examples)
AC-1: Add new item
- Given cart = []
- When addItem(cart, {id: "p1", name: "Watch", price_cents: 9999})
- Then cart = [{id:"p1", name:"Watch", price_cents:9999, quantity:1}]

AC-2: Add same item increments quantity
- Given cart = [{id:"p1", price_cents:1000, quantity:1}]
- When addItem(cart, {id:"p1", ...})
- Then item quantity = 2

AC-3: Remove item
- Given cart contains item with id "p1"
- When removeItem(cart, "p1")
- Then item no longer in cart

AC-4: Update quantity
- Given item exists
- When updateQuantity(cart, "p1", 3)
- Then item.quantity == 3
- When updateQuantity(cart, "p1", 0) -> item removed

AC-5: calculateTotal
- Given cart = [{id:"p1", price_cents:1000, quantity:2}, {id:"p2", price_cents:500, quantity:1}]
- Then calculateTotal(cart) == 2500

## Edge cases / validation
- price_cents must be integer >= 0 (otherwise throw)
- quantity must be integer (non-integers -> throw)
- Negative price or quantity -> throw
- updateQuantity on non-existent item -> throw

## Tests to produce later
- tests/cart.test.js (unit tests covering AC-1..AC-5 + edge cases)

p