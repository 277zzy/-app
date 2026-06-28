<template>
	<view class="page">
		<view class="profile" @tap="goLogin">
			<image class="avatar" src="/static/logo.png"></image>
			<view class="profile-info">
				<view class="nickname">{{ userInfo ? userInfo.nickname : '点击登录' }}</view>
				<view class="hint">会员权益、订单和地址管理</view>
			</view>
		</view>

		<view class="stats">
			<view class="stat">
				<text class="stat-num">2</text>
				<text class="stat-label">待付款</text>
			</view>
			<view class="stat">
				<text class="stat-num">1</text>
				<text class="stat-label">待收货</text>
			</view>
			<view class="stat">
				<text class="stat-num">5</text>
				<text class="stat-label">收藏</text>
			</view>
		</view>

		<view class="menu">
			<view class="menu-item" @tap="goOrders">
				<text>我的订单</text>
				<text class="arrow">›</text>
			</view>
			<view class="menu-item" @tap="goAddress">
				<text>收货地址</text>
				<text class="arrow">›</text>
			</view>
			<view class="menu-item" @tap="showTip">
				<text>优惠券</text>
				<text class="arrow">›</text>
			</view>
			<view class="menu-item" @tap="showTip">
				<text>联系客服</text>
				<text class="arrow">›</text>
			</view>
		</view>
	</view>
</template>

<script>
	import { getUserInfo } from '@/stores/user.js'

	export default {
		data() {
			return {
				userInfo: null
			}
		},
		onShow() {
			this.userInfo = getUserInfo()
		},
		methods: {
			goLogin() {
				if (!this.userInfo) {
					uni.navigateTo({
						url: '/pages/login/login'
					})
				}
			},
			goOrders() {
				uni.navigateTo({
					url: '/pages/order/list'
				})
			},
			goAddress() {
				uni.navigateTo({
					url: '/pages/address/list'
				})
			},
			showTip() {
				uni.showToast({
					title: '功能建设中',
					icon: 'none'
				})
			}
		}
	}
</script>

<style>
	.page {
		min-height: 100vh;
		background: #f6f7f9;
		padding: 24rpx;
		box-sizing: border-box;
	}

	.profile,
	.stats,
	.menu {
		background: #ffffff;
		border-radius: 12rpx;
	}

	.profile {
		display: flex;
		align-items: center;
		padding: 32rpx;
		margin-bottom: 20rpx;
	}

	.avatar {
		width: 112rpx;
		height: 112rpx;
		border-radius: 56rpx;
		margin-right: 24rpx;
		background: #f2f5f8;
	}

	.profile-info {
		flex: 1;
	}

	.nickname {
		color: #222222;
		font-size: 34rpx;
		font-weight: 700;
		margin-bottom: 10rpx;
	}

	.hint {
		color: #999999;
		font-size: 26rpx;
	}

	.stats {
		display: grid;
		grid-template-columns: repeat(3, 1fr);
		padding: 28rpx 0;
		margin-bottom: 20rpx;
	}

	.stat {
		display: flex;
		flex-direction: column;
		align-items: center;
	}

	.stat-num {
		color: #222222;
		font-size: 36rpx;
		font-weight: 700;
		margin-bottom: 8rpx;
	}

	.stat-label {
		color: #777777;
		font-size: 24rpx;
	}

	.menu-item {
		height: 96rpx;
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0 28rpx;
		border-bottom: 1rpx solid #eeeeee;
		color: #333333;
		font-size: 30rpx;
	}

	.menu-item:last-child {
		border-bottom: 0;
	}

	.arrow {
		color: #bbbbbb;
		font-size: 40rpx;
	}
</style>
