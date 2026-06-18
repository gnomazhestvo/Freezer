import datetime as dt
from decimal import Decimal

DATE_FORMAT = '%Y-%m-%d'

goods = {
    'Яйца': [{'amount': Decimal('1'),
              'expiration_date': dt.date(2023, 8, 1)}],
    'Морковь': [
        {'amount': Decimal('2'), 'expiration_date': dt.date(2023, 8, 1)},
        {'amount': Decimal('3'), 'expiration_date': dt.date(2023, 8, 6)}
    ],
    'Вода': [{'amount': Decimal('2.5'), 'expiration_date': None}]
}


def add(items, title, amount, expiration_date=None):
    """Добавляет информацию о товаре в словарь items."""
    # Проверка наличия названия товара в словаре.
    if title not in items:
        items[title] = []

    # Преобразование строки expiration_date в объект date.
    if expiration_date:
        expiration_date = dt.datetime.strptime(expiration_date, DATE_FORMAT).date()

    # Добавление информации о количестве и сроке годности товара в
    # список items[title]:
    item_info = {}
    item_info['amount'] = amount
    item_info['expiration_date'] = expiration_date if expiration_date else None

    items[title].append(item_info)


def add_by_note(items, note):
    """Добавляет в холодильник продукт, описанный строкой."""
    note = note.split()

    # Проверяем является ли последний элемент датой в формате %Y-%m-%d.
    try:
        expiration_date = note[-1]
        dt.datetime.strptime(expiration_date, DATE_FORMAT)
        note.pop()
    except ValueError:
        expiration_date = None
    # Формируем остальные значения.
    amount = Decimal(note.pop())
    title = ' '.join(note)
    # Формируем список.
    add(items, title, amount, expiration_date)


def find(items, needle):
    """Возвращает список элементов из items, которые содержат подстроку needle."""
    result = [item for item in items if needle.lower() in item.lower()]
    return result


def get_amount(items, needle):
    """Возвращает количество продуктов с заданной подстрокой в названии."""
    product_amount = Decimal(0)
    found_products = find(items, needle)
    for title in found_products:
        for product in items[title]:
            product_amount += product['amount']
    return product_amount


def get_expired(items, in_advance_days=0):
    """Проверяет продукты на истечение срока годности с заданным числом
    дней вперед и возвращает список продуктов с остаточным количеством."""
    result = []
    today_date = dt.datetime.today().date()
    # найти срок годности каждого продукта
    for product_title in items:
        amount = Decimal(0)
        for product in items[product_title]:
            expiration_limit = today_date + dt.timedelta(in_advance_days)
            exp_date = product['expiration_date']
            if exp_date and exp_date <= expiration_limit:
                amount += product['amount']
        if amount > 0:
            result.append((product_title, amount))
    return result


print(get_expired(goods))
