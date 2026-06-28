export function isLogin() {
	return Boolean(uni.getStorageSync('token'))
}

export function requireLogin() {
	if (isLogin()) {
		return true
	}

	uni.navigateTo({
		url: '/pages/login/login'
	})
	return false
}
