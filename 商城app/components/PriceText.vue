<template>
	<view class="price">
		<text class="symbol">¥</text>
		<text class="amount">{{ displayPrice }}</text>
		<text v-if="originPrice" class="origin">¥{{ displayOriginPrice }}</text>
	</view>
</template>

<script>
	import { formatPrice } from '@/utils/format.js'

	export default {
		props: {
			price: {
				type: [Number, String],
				default: 0
			},
			originPrice: {
				type: [Number, String],
				default: ''
			}
		},
		computed: {
			displayPrice() {
				return formatPrice(this.price)
			},
			displayOriginPrice() {
				return formatPrice(this.originPrice)
			}
		}
	}
</script>

<style>
	.price {
		display: flex;
		align-items: baseline;
		color: #e54d42;
	}

	.symbol {
		font-size: 24rpx;
	}

	.amount {
		font-size: 34rpx;
		font-weight: 700;
	}

	.origin {
		color: #999999;
		font-size: 24rpx;
		text-decoration: line-through;
		margin-left: 12rpx;
	}
</style>
