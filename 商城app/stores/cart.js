const CART_KEY = 'cartItems'

export function getCartItems() {
	return uni.getStorageSync(CART_KEY) || []
}

export function setCartItems(items) {
	uni.setStorageSync(CART_KEY, items)
}

export function addCartItem(item) {
	const items = getCartItems()
	const existed = items.find((cartItem) => cartItem.id === item.id)

	if (existed) {
		existed.count += item.count || 1
	} else {
		items.push({
			...item,
			count: item.count || 1,
			checked: true
		})
	}

	setCartItems(items)
}

export function clearCart() {
	uni.removeStorageSync(CART_KEY)
}
