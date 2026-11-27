# DerivDesk

Offline starter for a fictional options pricing and hedging simulator. It reads a synthetic fixture and calculates European call and put values, delta, gamma, and vega using a Black–Scholes reference model without dividends.

```sh
python3 deriv_desk.py examples/synthetic.json
```

The fixture produces a call near 10.4506 and a put near 5.5735. Vega is expressed per unit of volatility. The baseline uses the Python standard library and fictional inputs.

Proposed work covers American and barrier contracts, independent numerical references, seeded price paths, and a simulated daily hedging ledger.

[MIT License](LICENSE)
