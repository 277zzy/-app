<template>
	<view class="page">
		<view class="address" @tap="goAddress">
			<view class="address-head">
				<text class="address-title">默认地址</text>
				<text class="address-tag">默认</text>
			</view>
			<view class="address-user">{{ address.name }} {{ address.phone }}</view>
			<view class="address-detail">{{ address.region }} {{ address.detail }}</view>
		</view>

		<view class="goods-card">
			<view
				v-for="item in orderItems"
				:key="item.id"
				class="goods-item"
			>
				<image class="thumb" :src="item.cover" mode="aspectFit"></image>
				<view class="goods-info">
					<view class="goods-name">{{ item.name }}</view>
					<view class="goods-spec">规格：{{ item.spec }}</view>
					<view class="goods-bottom">
						<PriceText :price="item.price" />
						<text class="count">x{{ item.count }}</text>
					</view>
				</view>
			</view>
		</view>

		<view class="summary">
			<view class="summary-row">
				<text>商品金额</text>
				<text>￥{{ goodsTotal }}</text>
			</view>
			<view class="summary-row">
				<text>运费</text>
				<text>￥0.00</text>
			</view>
			<view class="summary-row">
				<text>优惠</text>
				<text class="discount">-￥10.00</text>
			</view>
		</view>

		<view class="footer">
			<view class="total">实付：￥{{ payTotal }}</view>
			<button class="submit" @tap="submitOrder">提交订单</button>
		</view>
	</view>
</template>

<script>
	import PriceText from '@/components/PriceText.vue'
	import { getAddressList } from '@/api/address.js'
	import { getCartList } from '@/api/cart.js'
	import { createOrder } from '@/api/order.js'
	import { getProductDetail } from '@/api/product.js'
	import { formatPrice } from '@/utils/format.js'

	export default {
		components: {
			PriceText
		},
		data() {
			return {
				address: {
					name: '',
					phone: '',
					region: '',
					detail: ''
				},
				orderItems: []
			}
		},
		computed: {
			goodsTotal() {
				const total = this.orderItems.reduce((sum, item) => sum + item.price * item.count, 0)
				return formatPrice(total)
			},
			payTotal() {
				const total = this.orderItems.reduce((sum, item) => sum + item.price * item.count, 0)
				return formatPrice(Math.max(total - 10, 0))
			}
		},
		onLoad(options) {
			this.loadAddress()
			if (options.id) {
				this.loadProductOrder(Number(options.id))
				return
			}

			this.loadCartOrder()
		},
		methods: {
			async loadAddress() {
				try {
					const list = await getAddressList()
					this.address = list.find((item) => item.isDefault) || list[0] || this.address
				} catch (err) {
					console.error('load address failed', err)
				}
			},
			async loadProductOrder(id) {
				try {
					const product = await getProductDetail(id)
					this.orderItems = [
						{
							id: product.id,
							name: product.name,
							price: product.price,
							cover: product.cover,
							spec: product.specs[0],
							count: 1
						}
					]
				} catch (err) {
					console.error('load product order failed', err)
				}
			},
			async loadCartOrder() {
				try {
					const checkedItems = (await getCartList()).filter((item) => item.checked)
					this.orderItems = checkedItems
				} catch (err) {
					console.error('load cart order failed', err)
				}
			},
			goAddress() {
				uni.navigateTo({
					url: '/pages/address/list'
				})
			},
			async submitOrder() {
				if (!this.orderItems.length) {
					uni.showToast({
						title: '请选择商品',
						icon: 'none'
					})
					return
				}

				await createOrder({
					addressId: this.address.id,
					items: this.orderItems
				})
				uni.showToast({
					title: '订单已提交',
					icon: 'success'
				})
				setTimeout(() => {
					uni.navigateTo({
						url: '/pages/order/list'
					})
				}, 600)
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

	.address,
	.goods-card,
	.summary {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 24rpx;
		margin-bottom: 20rpx;
	}

	.address-head {
		display: flex;
		align-items: center;
		justify-content: space-between;
		margin-bottom: 12rpx;
	}

	.address-title {
		color: #222222;
		font-size: 30rpx;
		font-weight: 700;
	}

	.address-tag {
		height: 36rpx;
		line-height: 36rpx;
		padding: 0 14rpx;
		border-radius: 18rpx;
		background: #fff3f1;
		color: #e54d42;
		font-size: 22rpx;
	}

	.address-user {
		color: #333333;
		font-size: 28rpx;
		margin-bottom: 8rpx;
	}

	.address-detail {
		color: #777777;
		font-size: 26rpx;
		line-height: 38rpx;
	}

	.goods-item {
		display: flex;
	}

	.thumb {
		width: 160rpx;
		height: 160rpx;
		border-radius: 10rpx;
		background: #f2f5f8;
		margin-right: 20rpx;
	}

	.goods-info {
		flex: 1;
		min-width: 0;
	}

	.goods-name {
		color: #222222;
		font-size: 28rpx;
		font-weight: 700;
		line-height: 38rpx;
	}

	.goods-spec {
		color: #999999;
		font-size: 24rpx;
		margin: 10rpx 0 16rpx;
	}

	.goods-bottom,
	.summary-row {
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	.count {
		color: #777777;
		font-size: 24rpx;
	}

	.summary-row {
		height: 56rpx;
		color: #333333;
		font-size: 28rpx;
	}

	.discount {
		color: #e54d42;
	}

	.footer {
		position: fixed;
		left: 0;
		right: 0;
		bottom: 0;
		height: 112rpx;
		background: #ffffff;
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0 24rpx;
		box-sizing: border-box;
		box-shadow: 0 -8rpx 24rpx rgba(35, 39, 47, 0.06);
	}

	.total {
		color: #e54d42;
		font-size: 32rpx;
		font-weight: 700;
	}

	.submit {
		width: 220rpx;
		height: 76rpx;
		line-height: 76rpx;
		border-radius: 38rpx;
		background: #e54d42;
		color: #ffffff;
		font-size: 28rpx;
		margin: 0;
	}
</style>
