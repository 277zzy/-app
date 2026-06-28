<template>
	<view class="page">
		<view v-if="cartItems.length" class="cart-list">
			<view
				v-for="item in cartItems"
				:key="item.id + item.spec"
				class="cart-item"
			>
				<view class="check" :class="{ checked: item.checked }" @tap="toggleItem(item)">
					<text v-if="item.checked">✓</text>
				</view>
				<image class="thumb" :src="item.cover" mode="aspectFit"></image>
				<view class="info">
					<view class="name">{{ item.name }}</view>
					<view class="spec">规格：{{ item.spec }}</view>
					<view class="bottom">
						<PriceText :price="item.price" />
						<view class="stepper">
							<text class="step" @tap="changeCount(item, -1)">-</text>
							<text class="count">{{ item.count }}</text>
							<text class="step" @tap="changeCount(item, 1)">+</text>
						</view>
					</view>
				</view>
			</view>
		</view>

		<EmptyState
			v-else
			title="购物车为空"
			desc="商品加入购物车后会显示在这里"
		/>

		<view v-if="cartItems.length" class="footer">
			<view class="all" @tap="toggleAll">
				<view class="check" :class="{ checked: allChecked }">
					<text v-if="allChecked">✓</text>
				</view>
				<text>全选</text>
			</view>
			<view class="total">合计：￥{{ totalPrice }}</view>
			<button class="submit" @tap="goConfirm">结算</button>
		</view>
	</view>
</template>

<script>
	import EmptyState from '@/components/EmptyState.vue'
	import PriceText from '@/components/PriceText.vue'
	import { getCartList, updateCartItem } from '@/api/cart.js'
	import { formatPrice } from '@/utils/format.js'

	export default {
		components: {
			EmptyState,
			PriceText
		},
		data() {
			return {
				cartItems: []
			}
		},
		computed: {
			allChecked() {
				return this.cartItems.length > 0 && this.cartItems.every((item) => item.checked)
			},
			totalPrice() {
				const total = this.cartItems
					.filter((item) => item.checked)
					.reduce((sum, item) => sum + item.price * item.count, 0)
				return formatPrice(total)
			}
		},
		onShow() {
			this.loadCart()
		},
		methods: {
			async loadCart() {
				try {
					this.cartItems = await getCartList()
				} catch (err) {
					console.error('load cart failed', err)
				}
			},
			async toggleItem(item) {
				item.checked = !item.checked
				await updateCartItem({
					id: item.id,
					spec: item.spec,
					checked: item.checked
				})
			},
			async toggleAll() {
				const checked = !this.allChecked
				this.cartItems.forEach((item) => {
					item.checked = checked
				})
				await Promise.all(this.cartItems.map((item) => updateCartItem({
					id: item.id,
					spec: item.spec,
					checked: item.checked
				})))
			},
			async changeCount(item, step) {
				const nextCount = item.count + step
				if (nextCount < 1) {
					return
				}
				item.count = nextCount
				await updateCartItem({
					id: item.id,
					spec: item.spec,
					count: item.count
				})
			},
			goConfirm() {
				uni.navigateTo({
					url: '/pages/order/confirm'
				})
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

	.cart-item {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 22rpx;
		display: flex;
		align-items: center;
		margin-bottom: 20rpx;
	}

	.check {
		width: 40rpx;
		height: 40rpx;
		border-radius: 20rpx;
		border: 2rpx solid #cccccc;
		display: flex;
		align-items: center;
		justify-content: center;
		color: #ffffff;
		font-size: 24rpx;
		margin-right: 18rpx;
		box-sizing: border-box;
	}

	.check.checked {
		background: #e54d42;
		border-color: #e54d42;
	}

	.thumb {
		width: 160rpx;
		height: 160rpx;
		border-radius: 10rpx;
		background: #f2f5f8;
		margin-right: 20rpx;
	}

	.info {
		flex: 1;
		min-width: 0;
	}

	.name {
		color: #222222;
		font-size: 28rpx;
		font-weight: 700;
		line-height: 38rpx;
	}

	.spec {
		color: #999999;
		font-size: 24rpx;
		margin: 10rpx 0 16rpx;
	}

	.bottom {
		display: flex;
		align-items: center;
		justify-content: space-between;
	}

	.stepper {
		display: flex;
		align-items: center;
		border: 1rpx solid #eeeeee;
		border-radius: 28rpx;
		overflow: hidden;
	}

	.step,
	.count {
		width: 52rpx;
		height: 52rpx;
		line-height: 52rpx;
		text-align: center;
		color: #333333;
		font-size: 28rpx;
	}

	.count {
		background: #f6f7f9;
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
		padding: 0 24rpx;
		box-sizing: border-box;
		box-shadow: 0 -8rpx 24rpx rgba(35, 39, 47, 0.06);
	}

	.all {
		display: flex;
		align-items: center;
		color: #333333;
		font-size: 28rpx;
		margin-right: 20rpx;
	}

	.total {
		flex: 1;
		color: #e54d42;
		font-size: 30rpx;
		font-weight: 700;
	}

	.submit {
		width: 180rpx;
		height: 76rpx;
		line-height: 76rpx;
		border-radius: 38rpx;
		background: #e54d42;
		color: #ffffff;
		font-size: 28rpx;
		margin: 0;
	}
</style>
