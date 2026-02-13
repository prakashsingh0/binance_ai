def validate_symbol(symbol: str):
    if not symbol or not symbol.endswith('USDT'):
        raise ValueError('Symbol must be end with \'USDT\' (e.g BTCUSDT)')
    return symbol.upper()

def validate_side(side:str):
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError('side must be BUY OR SELL')
    return side


def validate_order_type(order_type:str):
    order_type = order_type.upper()
    if order_type not in ['MARKET', 'LIMIT']:
        raise ValueError('Order type must be MARKET or LIMIT')
    return order_type


def validate_quantity(quantity:float)->float:
    if quantity <=0:
        raise ValueError('Quantity must be greater then 0')
    return quantity

def validate_price(price:float, order_type:str):
    if order_type == 'LIMIT' and (price is not price <= 0):
        raise ValueError('Price must be provided and > 0 for limit orders')
    return price
