from schemas.order import (OrderCreate, OrderUpdate, OrderSearch, OrderResponse)
from exceptions.order import OrderNotFoundException

_orders = []
_id_counter = 1

def create_order(data: OrderCreate) -> OrderResponse:
    global _id_counter

    order = {
        "id": _id_counter,
        "customer_name": data.customer_name,
        "total_amount": data.total_amount,
        "status": "pending"
    }

    _orders.append(order)
    _id_counter += 1

    return OrderResponse(**order)

def get_order(order_id: int) -> OrderResponse:
    for o in _orders:
        if o["id"] == order_id:
            return OrderResponse(**o)
    raise OrderNotFoundException(order_id)

def update_order(order_id: int, data: OrderUpdate) -> OrderResponse:
    for o in _orders:
        if o["id"] == order_id:
            update_data = data.model_dump(exclude_unset=True)
            o.update(update_data)
            return OrderResponse(**o)
    raise OrderNotFoundException(order_id)

def delete_order(order_id: int):
    for o in _orders:
        if o["id"] == order_id:
            _orders.remove(o)
            return
    raise OrderNotFoundException(order_id)

def search_orders(params: OrderSearch):
    result = _orders

    if params.customer_name:
        result = [
            o for o in result
            if params.customer_name.lower() in o["customer_name"].lower()
        ]

    if params.min_amount is not None:
        result = [o for o in result if o["total_amount"] >= params.min_amount]

    if params.max_amount is not None:
        result = [o for o in result if o["total_amount"] <= params.max_amount]

    if params.status:
        result = [o for o in result if o["status"] == params.status]

    return result

        