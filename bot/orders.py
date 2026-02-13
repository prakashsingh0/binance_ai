


def execute_order(client, symbol, side, order_type, quantity, price= None):
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity = quantity,
        price=price
    )

    return{
        'orderId': response.get('orderId'),
        'status': response.get('status'),
        'executedQty': response.get('executedQty'),
        'avgPrice': response.get('avgPrice', 'N/A')
    }