<template>
	<view class="page">
		<image class="cover" :src="product.cover" mode="aspectFit"></image>

		<view class="info">
			<view class="price-row">
				<PriceText :price="product.price" :origin-price="product.originPrice" />
				<text class="sales">已售 {{ product.sales }}</text>
			</view>
			<view class="name">{{ product.name }}</view>
			<view class="desc">{{ product.desc }}</view>
		</view>

		<view class="panel">
			<view class="panel-title">规格</view>
			<view class="spec-list">
				<view
					v-for="item in product.specs"
					:key="item"
					class="spec"
					:class="{ active: item === selectedSpec }"
					@tap="selectedSpec = item"
				>
					{{ item }}
				</view>
			</view>
		</view>

		<view class="panel">
			<view class="panel-title">商品详情</view>
			<view class="detail-line">正品保障，支持 7 天无理由退换。</view>
			<view class="detail-line">下单后 24 小时内发货，具体以订单页面为准。</view>
		</view>

		<view class="footer">
			<button class="cart-btn" @tap="addCart">加入购物车</button>
			<button class="buy-btn" @tap="buyNow">立即购买</button>
		</view>
	</view>
</template>

<script>
	import PriceText from '@/components/PriceText.vue'
	import { addToCart } from '@/api/cart.js'
	import { getProductDetail } from '@/api/product.js'

	export default {
		components: {
			PriceText
		},
		data() {
			return {
				product: {
					id: '',
					name: '',
					desc: '',
					price: 0,
					originPrice: 0,
					sales: 0,
					cover: '/static/logo.png',
					specs: []
				},
				selectedSpec: ''
			}
		},
		onLoad(options) {
			const id = Number(options.id || 1)
			this.loadDetail(id)
		},
		methods: {
			async loadDetail(id) {
				try {
					this.product = await getProductDetail(id)
					this.selectedSpec = this.product.specs[0]
				} catch (err) {
					console.error('load product detail failed', err)
				}
			},
			async addCart() {
				await addToCart({
					id: this.product.id,
					spec: this.selectedSpec,
					count: 1
				})
				uni.showToast({
					title: '已加入购物车'
				})
			},
			buyNow() {
				uni.navigateTo({
					url: `/pages/order/confirm?id=${this.product.id}`
				})
			}
		}
	}
</script>

<style>
	.page {
		min-height: 100vh;
		background: #f6f7f9;
		padding-bottom: 132rpx;
	}

	.cover {
		width: 100%;
		height: 560rpx;
		background: #ffffff;
	}

	.info,
	.panel {
		background: #ffffff;
		margin-top: 20rpx;
		padding: 24rpx;
	}

	.price-row {
		display: flex;
		align-items: center;
		justify-content: space-between;
		margin-bottom: 16rpx;
	}

	.sales {
		color: #999999;
		font-size: 24rpx;
	}

	.name {
		color: #222222;
		font-size: 36rpx;
		font-weight: 700;
		line-height: 48rpx;
		margin-bottom: 14rpx;
	}

	.desc,
	.detail-line {
		color: #777777;
		font-size: 28rpx;
		line-height: 44rpx;
	}

	.panel-title {
		color: #222222;
		font-size: 30rpx;
		font-weight: 700;
		margin-bottom: 20rpx;
	}

	.spec-list {
		display: flex;
		flex-wrap: wrap;
		gap: 16rpx;
	}

	.spec {
		height: 64rpx;
		line-height: 64rpx;
		padding: 0 28rpx;
		border-radius: 32rpx;
		background: #f2f5f8;
		color: #333333;
		font-size: 26rpx;
	}

	.spec.active {
		background: #fff3f1;
		color: #e54d42;
	}

	.footer {
		position: fixed;
		left: 0;
		right: 0;
		bottom: 0;
		display: flex;
		gap: 20rpx;
		padding: 18rpx 24rpx;
		background: #ffffff;
		box-sizing: border-box;
		box-shadow: 0 -8rpx 24rpx rgba(35, 39, 47, 0.06);
	}

	.cart-btn,
	.buy-btn {
		flex: 1;
		height: 80rpx;
		line-height: 80rpx;
		border-radius: 40rpx;
		font-size: 30rpx;
		margin: 0;
	}

	.cart-btn {
		background: #fff3f1;
		color: #e54d42;
	}

	.buy-btn {
		background: #e54d42;
		color: #ffffff;
	}
</style>
