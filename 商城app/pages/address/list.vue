<template>
	<view class="page">
		<view
			v-for="item in addresses"
			:key="item.id"
			class="address-card"
		>
			<view class="top">
				<view class="user">
					<text class="name">{{ item.name }}</text>
					<text class="phone">{{ item.phone }}</text>
				</view>
				<text v-if="item.isDefault" class="default-tag">默认</text>
			</view>
			<view class="detail">{{ item.region }} {{ item.detail }}</view>
			<view class="actions">
				<button class="plain-btn">编辑</button>
				<button class="plain-btn" @tap="removeAddress(item.id)">删除</button>
			</view>
		</view>

		<button class="add-btn" @tap="addAddress">新增地址</button>
	</view>
</template>

<script>
	import { deleteAddress, getAddressList } from '@/api/address.js'

	export default {
		data() {
			return {
				addresses: []
			}
		},
		onShow() {
			this.loadAddresses()
		},
		methods: {
			async loadAddresses() {
				try {
					this.addresses = await getAddressList()
				} catch (err) {
					console.error('load addresses failed', err)
				}
			},
			addAddress() {
				uni.showToast({
					title: '地址表单后续接入',
					icon: 'none'
				})
			},
			async removeAddress(id) {
				await deleteAddress(id)
				this.loadAddresses()
			}
		}
	}
</script>

<style>
	.page {
		min-height: 100vh;
		background: #f6f7f9;
		padding: 24rpx 24rpx 132rpx;
		box-sizing: border-box;
	}

	.address-card {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 24rpx;
		margin-bottom: 20rpx;
	}

	.top,
	.actions,
	.user {
		display: flex;
		align-items: center;
	}

	.top {
		justify-content: space-between;
		margin-bottom: 12rpx;
	}

	.name {
		color: #222222;
		font-size: 30rpx;
		font-weight: 700;
		margin-right: 20rpx;
	}

	.phone {
		color: #777777;
		font-size: 26rpx;
	}

	.default-tag {
		height: 36rpx;
		line-height: 36rpx;
		padding: 0 14rpx;
		border-radius: 18rpx;
		background: #fff3f1;
		color: #e54d42;
		font-size: 22rpx;
	}

	.detail {
		color: #333333;
		font-size: 28rpx;
		line-height: 42rpx;
		margin-bottom: 20rpx;
	}

	.actions {
		justify-content: flex-end;
		gap: 16rpx;
	}

	.plain-btn {
		width: 120rpx;
		height: 56rpx;
		line-height: 56rpx;
		border-radius: 28rpx;
		background: #ffffff;
		color: #333333;
		border: 1rpx solid #dddddd;
		font-size: 24rpx;
		margin: 0;
	}

	.add-btn {
		position: fixed;
		left: 24rpx;
		right: 24rpx;
		bottom: 24rpx;
		height: 88rpx;
		line-height: 88rpx;
		border-radius: 44rpx;
		background: #e54d42;
		color: #ffffff;
		font-size: 30rpx;
	}
</style>
