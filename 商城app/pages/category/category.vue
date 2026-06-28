<template>
	<view class="page">
		<view class="sidebar">
			<view
				v-for="item in categories"
				:key="item.id"
				class="category-item"
				:class="{ active: item.id === currentId }"
				@tap="currentId = item.id"
			>
				{{ item.name }}
			</view>
		</view>

		<scroll-view class="content" scroll-y>
			<view class="category-panel">
				<view class="panel-title">{{ currentCategory.name }}</view>
				<view class="sub-grid">
					<view
						v-for="name in currentCategory.children"
						:key="name"
						class="sub-item"
					>
						<view class="sub-icon">{{ name.slice(0, 1) }}</view>
						<text>{{ name }}</text>
					</view>
				</view>
			</view>

			<view class="section-head">
				<text class="section-title">商品列表</text>
				<text class="count">{{ categoryProducts.length }} 件</text>
			</view>

			<view class="product-list">
				<view
					v-for="item in categoryProducts"
					:key="item.id"
					class="product-row"
					@tap="goDetail(item.id)"
				>
					<image class="thumb" :src="item.cover" mode="aspectFit"></image>
					<view class="row-info">
						<view class="row-name">{{ item.name }}</view>
						<view class="row-desc">{{ item.desc }}</view>
						<view class="row-bottom">
							<PriceText :price="item.price" />
							<text class="sales">已售 {{ item.sales }}</text>
						</view>
					</view>
				</view>
			</view>
		</scroll-view>
	</view>
</template>

<script>
	import PriceText from '@/components/PriceText.vue'
	import { getCategoryList, getProductList } from '@/api/product.js'

	export default {
		components: {
			PriceText
		},
		data() {
			return {
				currentId: 1,
				categories: [],
				products: []
			}
		},
		computed: {
			currentCategory() {
				return this.categories.find((item) => item.id === this.currentId) || {
					name: '',
					children: []
				}
			},
			categoryProducts() {
				if (this.currentId === 1) {
					return this.products
				}
				return this.products.filter((item) => item.categoryId === this.currentId)
			}
		},
		onLoad() {
			this.loadData()
		},
		methods: {
			async loadData() {
				try {
					const result = await Promise.all([
						getCategoryList(),
						getProductList()
					])
					this.categories = result[0]
					this.products = result[1]
					this.currentId = this.categories[0] ? this.categories[0].id : 1
				} catch (err) {
					console.error('load category data failed', err)
				}
			},
			goDetail(id) {
				uni.navigateTo({
					url: `/pages/product/detail?id=${id}`
				})
			}
		}
	}
</script>

<style>
	.page {
		height: 100vh;
		display: flex;
		background: #f6f7f9;
	}

	.sidebar {
		width: 180rpx;
		background: #ffffff;
	}

	.category-item {
		height: 96rpx;
		display: flex;
		align-items: center;
		justify-content: center;
		color: #666666;
		font-size: 28rpx;
	}

	.category-item.active {
		color: #e54d42;
		background: #f6f7f9;
		font-weight: 700;
	}

	.content {
		flex: 1;
		height: 100vh;
		box-sizing: border-box;
		padding: 24rpx;
	}

	.category-panel {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 24rpx;
		margin-bottom: 24rpx;
	}

	.panel-title {
		color: #222222;
		font-size: 32rpx;
		font-weight: 700;
		margin-bottom: 20rpx;
	}

	.sub-grid {
		display: grid;
		grid-template-columns: repeat(3, 1fr);
		gap: 20rpx;
	}

	.sub-item {
		display: flex;
		flex-direction: column;
		align-items: center;
		color: #333333;
		font-size: 24rpx;
	}

	.sub-icon {
		width: 72rpx;
		height: 72rpx;
		border-radius: 36rpx;
		background: #f2f5f8;
		display: flex;
		align-items: center;
		justify-content: center;
		color: #2364aa;
		font-weight: 700;
		margin-bottom: 10rpx;
	}

	.section-head {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 16rpx;
	}

	.section-title {
		color: #222222;
		font-size: 30rpx;
		font-weight: 700;
	}

	.count {
		color: #999999;
		font-size: 24rpx;
	}

	.product-row {
		background: #ffffff;
		border-radius: 12rpx;
		padding: 20rpx;
		margin-bottom: 20rpx;
		display: flex;
	}

	.thumb {
		width: 160rpx;
		height: 160rpx;
		border-radius: 10rpx;
		background: #f2f5f8;
		margin-right: 20rpx;
	}

	.row-info {
		flex: 1;
		min-width: 0;
	}

	.row-name {
		color: #222222;
		font-size: 28rpx;
		font-weight: 700;
		line-height: 38rpx;
	}

	.row-desc {
		color: #777777;
		font-size: 24rpx;
		line-height: 34rpx;
		margin: 8rpx 0 12rpx;
	}

	.row-bottom {
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	.sales {
		color: #999999;
		font-size: 22rpx;
	}
</style>
