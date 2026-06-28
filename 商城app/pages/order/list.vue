<template>
	<view class="page">
		<view
			v-for="item in orders"
			:key="item.id"
			class="order-card"
		>
			<view class="order-head">
				<text class="order-id">订单号：{{ item.id }}</text>
				<text class="status">{{ item.status }}</text>
			</view>
			<view class="order-body">
				<image class="thumb" src="/static/logo.png" mode="aspectFit"></image>
				<view class="info">
					<view class="name">{{ item.productName }}</view>
					<view class="meta">共 {{ item.count }} 件商品</view>
					<view class="total">实付：￥{{ item.total.toFixed(2) }}</view>
				</view>
			</view>
			<view class="actions">
				<button class="plain-btn">查看详情</button>
				<button class="primary-btn">再次购买</button>
			</view>
		</view>
	</view>
</template>

<script>
	import { getOrderList } from '@/api/order.js'

	export default {
		data() {
			return {
				orders: []
			}
		},
		onShow() {
			this.loadOrders()
		},
		methods: {
			async loadOrders() {
				try {
					this.orders = await getOrderList()
				} catch (err) {
					console.error('load orders failed', err)
				}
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

	.order-card {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 24rpx;
		margin-bottom: 20rpx;
	}

	.order-head,
	.order-body,
	.actions {
		display: flex;
		align-items: center;
	}

	.order-head {
		justify-content: space-between;
		margin-bottom: 20rpx;
	}

	.order-id {
		color: #777777;
		font-size: 24rpx;
	}

	.status {
		color: #e54d42;
		font-size: 26rpx;
		font-weight: 700;
	}

	.thumb {
		width: 140rpx;
		height: 140rpx;
		border-radius: 10rpx;
		background: #f2f5f8;
		margin-right: 20rpx;
	}

	.info {
		flex: 1;
	}

	.name {
		color: #222222;
		font-size: 28rpx;
		font-weight: 700;
	}

	.meta {
		color: #999999;
		font-size: 24rpx;
		margin: 12rpx 0;
	}

	.total {
		color: #333333;
		font-size: 28rpx;
	}

	.actions {
		justify-content: flex-end;
		gap: 16rpx;
		margin-top: 22rpx;
	}

	.plain-btn,
	.primary-btn {
		width: 160rpx;
		height: 64rpx;
		line-height: 64rpx;
		border-radius: 32rpx;
		font-size: 24rpx;
		margin: 0;
	}

	.plain-btn {
		background: #ffffff;
		color: #333333;
		border: 1rpx solid #dddddd;
	}

	.primary-btn {
		background: #e54d42;
		color: #ffffff;
	}
</style>
