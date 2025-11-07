from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import db_helper  # contains get_order_status()

app = FastAPI()

@app.post("/")
async def handle_request(request: Request):
    payload = await request.json()

    # Extract intent and parameters
    intent = payload["queryResult"]["intent"]["displayName"]
    parameters = payload["queryResult"].get("parameters", {})

    intent_handler_dict={
           'order.add-context:ongoing-order':add_to_order,
           #'order.complete-context:ongoing-order':complete_order,
           # 'order.remove-context:ongoing-order':remove_from_order,
           'track.order-context:ongoing-tracking':track_order_handler
}

    return intent_handler_dict[intent](parameters)


def add_to_order(parameters:dict):
    food_items = parameters.get("food-item")
    quantity = parameters.get("number")

    if len(food_items) != len(quantity):
        fulfillment_text="sorry i didn't understand.can you please specify the food item and quantity"
    else:
        fulfillment_text=f"Received {food_items} food items and {quantity} food items"
    return JSONResponse(content=
                            {"fulfillmentText":fulfillment_text})


def track_order_handler(parameters: dict):
    """Handle track.order-context:ongoing-tracking intent"""
    order_id = int(parameters.get("order_id"))

    if not order_id:
        fulfillment_text = "Please provide a valid order ID."
    else:
        order_status = db_helper.get_order_status(order_id)
        if order_status:
            fulfillment_text = f" The order status for ID {order_id} is: {order_status}"
        else:
            fulfillment_text = f" No order found with ID {order_id}"

    return JSONResponse(content={
        "fulfillmentText": fulfillment_text
    })
