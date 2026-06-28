import { API_BASE_URL } from '@/config/index.js'

export function request(options) {
	return new Promise((resolve, reject) => {
		uni.request({
			url: API_BASE_URL + options.url,
			method: options.method || 'GET',
			data: options.data || {},
			header: {
				Authorization: uni.getStorageSync('token') || '',
				...(options.header || {})
			},
			success: (res) => {
				if (res.statusCode >= 200 && res.statusCode < 300) {
					if (res.data && typeof res.data === 'object' && 'code' in res.data) {
						if (res.data.code === 0) {
							resolve(res.data.data)
							return
						}

						uni.showToast({
							title: res.data.message || '请求失败',
							icon: 'none'
						})
						reject(res.data)
						return
					}

					resolve(res.data)
					return
				}

				uni.showToast({
					title: (res.data && res.data.message) || '请求失败',
					icon: 'none'
				})
				reject(res)
			},
			fail: (err) => {
				uni.showToast({
					title: '网络异常',
					icon: 'none'
				})
				reject(err)
			}
		})
	})
}
