from data.mock_data import addresses
from utils.response import find_by_id


def list_addresses():
    return addresses


def add_address(body):
    next_id = max([item["id"] for item in addresses], default=0) + 1
    address = {
        "id": next_id,
        "name": body.get("name", ""),
        "phone": body.get("phone", ""),
        "region": body.get("region", ""),
        "detail": body.get("detail", ""),
        "isDefault": bool(body.get("isDefault", False)),
    }

    if address["isDefault"]:
        clear_default_address()
    addresses.append(address)
    return address


def update_address(address_id, body):
    address = find_by_id(addresses, address_id)
    if not address:
        return None

    if body.get("isDefault"):
        clear_default_address()
    address.update(body)
    return address


def delete_address(address_id):
    addresses[:] = [item for item in addresses if str(item["id"]) != str(address_id)]
    return True


def clear_default_address():
    for address in addresses:
        address["isDefault"] = False
