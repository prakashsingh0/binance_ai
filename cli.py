import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import execute_order
from bot.validators import *
from bot.logging_config import setup_logger


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    logger = setup_logger()


    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)


        print('='*50)
        print('order request summary'.upper().center(50))
        print('='*50)

        print(f'Symbol: {symbol}')
        print(f'Side:   {side}')
        print(f'Type:   {order_type}')
        print(f'Quantity:   {quantity}')
        if order_type == 'LIMIT':
            print(f'Price:  {price}')


        client = BinanceFuturesClient(
            api_key=os.getenv('BINANCE_API_KEY'),
            api_secret=os.getenv('BANANCE_API_SECRET'),
            logger=logger
        )

        result = execute_order(client, symbol, side, order_type, quantity,price)

        print('-'*50)
        print('order response'.upper().center(50))
        print('-'*50)
        print(f'Order Id: {result['orderId']}')
        print(f'Status: {result['status']}')
        print(f'Executed Qty:   {result['executedQty']}')
        print(f'Avg Price:  {result['avgPrice']}')


    except Exception as e:
        logger.error(str(e))
        print(f'\nError:    {str(e)}')




if __name__ == '__main__':
    main()