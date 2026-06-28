import { request } from '@/utils/request.js'

export function getProductList(data) {
	return request({
		url: '/products',
		method: 'GET',
		data
	})
}

export function getProductDetail(id) {
	return request({
		url: `/products/${id}`,
		method: 'GET'
	})
}

export function getCategoryList() {
	return request({
		url: '/categories',
		method: 'GET'
	})
}
