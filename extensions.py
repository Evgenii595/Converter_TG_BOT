import requests
import json
from config import keys, TOKEN_API

class ConversionException(Exception):
    pass

class get_price:
    @staticmethod
    def convert(quote: str, base: str, amount: str):
        if quote == base:
            raise ConversionException(f'Одинаковые валюты {base}.')
        
        try:
            quote_ticker = keys[quote]
        except KeyError:
            raise ConversionException(f'Валюта {quote} не найдена')
        try:
            base_ticker = keys[base]
        except KeyError:
            raise ConversionException(f'Валюта {base} не найдена')
        
        try:
            amount = float(amount)
        except ValueError:
            raise ConversionException(f'Неверное количество {amount}')

        url = f'https://api.exchangeratesapi.io/v1/latest?access_key={TOKEN_API}'
        r = requests.get(url)
        data = json.loads(r.content)
        
        if not data['success']:
            raise ConversionException('Ошибка получения курса')
        
        rates = data['rates']
        
        if quote_ticker == 'EUR':
            result = rates[base_ticker] * amount
        elif base_ticker == 'EUR':
            result = amount / rates[quote_ticker]
        else:
            # через евро
            eur = amount / rates[quote_ticker]
            result = eur * rates[base_ticker]
            
        return round(result, 2)