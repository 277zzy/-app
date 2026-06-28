<template>
	<view class="empty">
		<text class="empty-title">{{ title }}</text>
		<text class="empty-desc">{{ desc }}</text>
	</view>
</template>

<script>
	export default {
		props: {
			title: {
				type: String,
				default: '暂无数据'
			},
			desc: {
				type: String,
				default: '稍后再来看看'
			}
		}
	}
</script>

<style>
	.empty {
		min-height: 360rpx;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		color: #999999;
	}

	.empty-title {
		font-size: 30rpx;
		margin-bottom: 12rpx;
	}

	.empty-desc {
		font-size: 26rpx;
	}
</style>
