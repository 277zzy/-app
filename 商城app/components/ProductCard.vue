<template>
	<view class="product-card" @tap="$emit('tap')">
		<view class="image-wrap">
			<image class="product-image" :src="product.cover" mode="aspectFit"></image>
			<text v-if="product.tag" class="tag">{{ product.tag }}</text>
		</view>
		<view class="body">
			<view class="product-name">{{ product.name }}</view>
			<view class="desc">{{ product.desc }}</view>
			<view class="bottom">
				<PriceText :price="product.price" :origin-price="product.originPrice" />
				<text class="sales">已售 {{ product.sales || 0 }}</text>
			</view>
		</view>
	</view>
</template>

<script>
	import PriceText from '@/components/PriceText.vue'

	export default {
		components: {
			PriceText
		},
		props: {
			product: {
				type: Object,
				required: true
			}
		}
	}
</script>

<style>
	.product-card {
		background: #ffffff;
		border-radius: 12rpx;
		overflow: hidden;
		box-shadow: 0 8rpx 24rpx rgba(35, 39, 47, 0.06);
	}

	.image-wrap {
		position: relative;
		height: 260rpx;
		background: #f2f5f8;
		display: flex;
		align-items: center;
		justify-content: center;
	}

	.product-image {
		width: 180rpx;
		height: 180rpx;
	}

	.tag {
		position: absolute;
		left: 14rpx;
		top: 14rpx;
		height: 36rpx;
		line-height: 36rpx;
		padding: 0 14rpx;
		border-radius: 18rpx;
		background: #e54d42;
		color: #ffffff;
		font-size: 22rpx;
	}

	.body {
		padding: 16rpx;
	}

	.product-name {
		height: 80rpx;
		color: #222222;
		font-size: 28rpx;
		line-height: 40rpx;
		font-weight: 700;
		overflow: hidden;
	}

	.desc {
		height: 64rpx;
		color: #777777;
		font-size: 24rpx;
		line-height: 32rpx;
		margin: 8rpx 0 12rpx;
		overflow: hidden;
	}

	.bottom {
		display: flex;
		flex-direction: column;
		gap: 8rpx;
	}

	.sales {
		color: #999999;
		font-size: 22rpx;
	}
</style>
