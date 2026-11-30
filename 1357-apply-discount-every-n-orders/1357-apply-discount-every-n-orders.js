/**
 * @param {number} n
 * @param {number} discount
 * @param {number[]} products
 * @param {number[]} prices
 */
var Cashier = function(n, discount, products, prices) {
    this.n = this.left = n;
    this.rate = (100 - discount) / 100;
    this.price = new Map();
    for (let i = 0; i < products.length; i++)
        this.price.set(products[i], prices[i]);
};

/**
 * @param {number[]} product
 * @param {number[]} amount
 * @return {number}
 */
Cashier.prototype.getBill = function(product, amount) {
    let bill = 0;
    for (let i = 0; i < product.length; i++)
        bill += this.price.get(product[i]) * amount[i];
    if (--this.left) return bill;
    this.left = this.n;
    return bill * this.rate;
};
