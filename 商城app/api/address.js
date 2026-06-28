import { request } from '@/utils/request.js'

export function getAddressList() {
	return request({
		url: '/address',
		method: 'GET'
	})
}

export function addAddress(data) {
	return request({
		url: '/address',
		method: 'POST',
		data
	})
}

export function updateAddress(id, data) {
	return request({
		url: `/address/${id}`,
		method: 'PUT',
		data
	})
}

export function deleteAddress(id) {
	return request({
		url: `/address/${id}`,
		method: 'DELETE'
	})
}
