<template>
	<view class="page">
		<view class="brand">
			<image class="logo" src="/static/logo.png"></image>
			<view class="title">商城 App</view>
			<view class="subtitle">登录后同步购物车和订单</view>
		</view>

		<view class="form">
			<input class="input" v-model="form.username" placeholder="请输入账号" />
			<input class="input" v-model="form.password" password placeholder="请输入密码" />
			<button class="submit" @tap="handleLogin">登录</button>
		</view>
	</view>
</template>

<script>
	import { login } from '@/api/user.js'
	import { setToken, setUserInfo } from '@/stores/user.js'

	export default {
		data() {
			return {
				form: {
					username: '',
					password: ''
				}
			}
		},
		methods: {
			async handleLogin() {
				const data = await login(this.form)
				setToken(data.token)
				setUserInfo(data.userInfo)
				uni.showToast({
					title: '登录成功'
				})
				setTimeout(() => {
					uni.navigateBack()
				}, 500)
			}
		}
	}
</script>

<style>
	.page {
		min-height: 100vh;
		background: #ffffff;
		padding: 72rpx 40rpx;
		box-sizing: border-box;
	}

	.brand {
		display: flex;
		flex-direction: column;
		align-items: center;
		margin-bottom: 72rpx;
	}

	.logo {
		width: 128rpx;
		height: 128rpx;
		border-radius: 32rpx;
		background: #f2f5f8;
		margin-bottom: 24rpx;
	}

	.title {
		font-size: 44rpx;
		font-weight: 700;
		color: #222222;
		margin-bottom: 12rpx;
	}

	.subtitle {
		color: #999999;
		font-size: 26rpx;
	}

	.form {
		background: #f6f7f9;
		border-radius: 16rpx;
		padding: 32rpx;
	}

	.input {
		height: 88rpx;
		background: #ffffff;
		border-radius: 12rpx;
		padding: 0 24rpx;
		box-sizing: border-box;
		margin-bottom: 24rpx;
		font-size: 30rpx;
	}

	.submit {
		margin-top: 24rpx;
		height: 88rpx;
		line-height: 88rpx;
		background: #e54d42;
		color: #ffffff;
		border-radius: 44rpx;
		font-size: 30rpx;
	}
</style>
