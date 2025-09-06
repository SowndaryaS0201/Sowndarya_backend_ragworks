from app.repositories import items_repo

async def get_item_service(db, item_id: int):
    return await items_repo.get_item_by_id(db, item_id)
