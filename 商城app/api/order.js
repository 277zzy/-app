import { request } from '@/utils/request.js'

export function createOrder(data) {
	return request({
		url: '/orders/create',
		method: 'POST',
		data
	})
}

export function getOrderList(data) {
	return request({
		url: '/orders',
		method: 'GET',
		data
	})
}

export function getOrderDetail(id) {
	return request({
		url: `/orders/${id}`,
		method: 'GET'
	})
}
