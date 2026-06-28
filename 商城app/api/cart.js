import { request } from '@/utils/request.js'

export function getCartList() {
	return request({
		url: '/cart',
		method: 'GET'
	})
}

export function addToCart(data) {
	return request({
		url: '/cart/add',
		method: 'POST',
		data
	})
}

export function updateCartItem(data) {
	return request({
		url: '/cart/update',
		method: 'POST',
		data
	})
}

export function deleteCartItem(data) {
	return request({
		url: '/cart/delete',
		method: 'POST',
		data
	})
}
