import { request } from '@/utils/request.js'

export function login(data) {
	return request({
		url: '/login',
		method: 'POST',
		data
	})
}

export function getProfile() {
	return request({
		url: '/user/profile',
		method: 'GET'
	})
}
