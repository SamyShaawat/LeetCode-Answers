class Cashier {
    private final int n;
    private int left;
    private final double rate;
    private final Map<Integer, Integer> price = new HashMap<>();

    public Cashier(int n, int discount, int[] products, int[] prices) {
        this.n = left = n;
        rate = (100 - discount) / 100.0;
        for (int i = 0; i < products.length; i++)
            price.put(products[i], prices[i]);
    }

    public double getBill(int[] product, int[] amount) {
        double bill = 0;
        for (int i = 0; i < product.length; i++)
            bill += price.get(product[i]) * amount[i];
        if (--left > 0) return bill;
        left = n;
        return bill * rate;
    }
}
