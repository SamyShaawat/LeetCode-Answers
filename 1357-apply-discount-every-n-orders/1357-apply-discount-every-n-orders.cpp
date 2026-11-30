class Cashier {
    int n, left;
    double rate;
    unordered_map<int, int> price;

public:
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices)
        : n(n), left(n), rate((100 - discount) / 100.0) {
        price.reserve(products.size());
        for (size_t i = 0; i < products.size(); ++i)
            price[products[i]] = prices[i];
    }

    double getBill(vector<int> product, vector<int> amount) {
        double bill = 0;
        for (size_t i = 0; i < product.size(); ++i)
            bill += price[product[i]] * amount[i];
        if (--left) return bill;
        left = n;
        return bill * rate;
    }
};
