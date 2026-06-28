export function getToken() {
	return uni.getStorageSync('token')
}

export function setToken(token) {
	uni.setStorageSync('token', token)
}

export function clearToken() {
	uni.removeStorageSync('token')
}

export function getUserInfo() {
	return uni.getStorageSync('userInfo') || null
}

export function setUserInfo(userInfo) {
	uni.setStorageSync('userInfo', userInfo)
}

export function clearUserInfo() {
	uni.removeStorageSync('userInfo')
}
