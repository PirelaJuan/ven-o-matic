from fastapi import FastAPI, Response, status, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Global state
coins_inserted: int = 0
inventory: dict = {"1": 5, "2": 5, "3": 5}


class CoinInput(BaseModel):
    coin: int


@app.put("/", status_code=status.HTTP_204_NO_CONTENT)
def insert_coin(coin_input: CoinInput, response: Response):
    global coins_inserted
    coins_inserted += 1
    response.headers["X-Coins"] = str(coins_inserted)
    return None


@app.delete("/", status_code=status.HTTP_204_NO_CONTENT)
def return_coins(response: Response):
    global coins_inserted
    coins_to_return = coins_inserted
    coins_inserted = 0
    response.headers["X-Coins"] = str(coins_to_return)
    return None


@app.get("/inventory", status_code=status.HTTP_200_OK)
def get_inventory():
    return list(inventory.values())


@app.get("/inventory/{item_id}", status_code=status.HTTP_200_OK)
def get_inventory_item(item_id: str):
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item not found")
    return inventory[item_id]


@app.put("/inventory/{item_id}")
def purchase_item(item_id: str, response: Response):
    global coins_inserted
    
    # 1. 404 Check: Invalid ID or Out of Stock
    if item_id not in inventory or inventory[item_id] == 0:
        raise HTTPException(
            status_code=404,
            detail="Item not found or out of stock",
            headers={"X-Coins": str(coins_inserted)}
        )

    # 2. 403 Check: Insufficient Funds (Price is 2 coins)
    if coins_inserted < 2:
        raise HTTPException(
            status_code=403,
            detail="Insufficient funds",
            headers={"X-Coins": str(coins_inserted)}
        )
    
    # Success
    inventory[item_id] -= 1
    change = coins_inserted - 2
    coins_inserted = 0
    
    response.status_code = status.HTTP_200_OK
    response.headers["X-Coins"] = str(change)
    response.headers["X-Inventory-Remaining"] = str(inventory[item_id])
    return {"quantity": 1}
