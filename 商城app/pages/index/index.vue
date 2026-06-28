<template>
	<scroll-view class="page" scroll-y>
		<view class="hero">
			<view class="status-row">
				<view>
					<view class="eyebrow">GOODMALL</view>
					<view class="title">精选好物</view>
				</view>
				<view class="header-actions">
					<view class="icon-button" @tap="handleSearch">搜</view>
					<view class="icon-button" @tap="showTip">铃</view>
				</view>
			</view>

			<view class="search" @tap="handleSearch">
				<text class="search-icon">搜</text>
				<text class="search-text">搜索耳机、坚果、收纳好物</text>
			</view>

			<view class="quick-stats">
				<view v-for="item in serviceTags" :key="item.label" class="quick-stat">
					<text class="quick-icon">{{ item.icon }}</text>
					<text>{{ item.label }}</text>
				</view>
			</view>
		</view>

		<view class="content">
			<scroll-view class="category-scroll" scroll-x show-scrollbar="false">
				<view class="category-track">
					<view
						v-for="(item, index) in displayCategories"
						:key="item.id"
						class="category-pill"
						:class="{ active: index === 0 }"
						@tap="goCategory"
					>
						<view class="category-icon" :style="{ background: categoryColors[index % categoryColors.length] }">
							{{ item.icon || item.name.slice(0, 1) }}
						</view>
						<text>{{ item.name }}</text>
					</view>
				</view>
			</scroll-view>

			<swiper class="banner" circular autoplay indicator-dots indicator-color="rgba(255,255,255,0.45)" indicator-active-color="#ffffff">
				<swiper-item v-for="item in banners" :key="item.id">
					<view class="banner-item" :style="{ background: item.color }" @tap="goCategory">
						<view class="banner-copy">
							<text class="banner-kicker">{{ item.kicker }}</text>
							<text class="banner-title">{{ item.title }}</text>
							<text class="banner-subtitle">{{ item.subtitle }}</text>
							<view class="banner-button">{{ item.action }}</view>
						</view>
						<view class="banner-visual">
							<view class="visual-ring"></view>
							<image class="banner-image" src="/static/logo.png" mode="aspectFit"></image>
						</view>
					</view>
				</swiper-item>
			</swiper>

			<view class="promo-grid">
				<view class="promo-card flash" @tap="goDetail(firstProduct.id)">
					<view class="promo-label">限时秒杀</view>
					<view class="promo-title">{{ firstProduct.name }}</view>
					<view class="promo-footer">
						<text class="promo-price">¥{{ formatAmount(firstProduct.price) }}</text>
						<text class="promo-link">马上抢</text>
					</view>
				</view>
				<view class="promo-card member" @tap="goCategory">
					<view class="promo-label">会员专享</view>
					<view class="promo-title">品质生活清单</view>
					<view class="promo-footer">
						<text class="promo-price">低至 7 折</text>
						<text class="promo-link">去看看</text>
					</view>
				</view>
			</view>

			<view class="section-head">
				<view>
					<view class="section-title">今日推荐</view>
					<view class="section-subtitle">按热度和销量为你精选</view>
				</view>
				<text class="section-more" @tap="goCategory">全部</text>
			</view>

			<view class="product-grid">
				<ProductCard
					v-for="item in products"
					:key="item.id"
					:product="item"
					@tap="goDetail(item.id)"
				/>
			</view>
		</view>
	</scroll-view>
</template>

<script>
	import ProductCard from '@/components/ProductCard.vue'
	import { getCategoryList, getProductList } from '@/api/product.js'
	import { formatPrice } from '@/utils/format.js'

	const fallbackCategories = [
		{ id: 'recommend', name: '推荐', icon: '荐' },
		{ id: 'digital', name: '数码', icon: '数' },
		{ id: 'fashion', name: '服饰', icon: '衣' },
		{ id: 'home', name: '家居', icon: '居' },
		{ id: 'food', name: '食品', icon: '食' }
	]

	const fallbackProducts = [
		{
			id: 1,
			name: '无线蓝牙耳机 Pro',
			desc: '主动降噪，长续航，通勤和运动都适合。',
			price: 199,
			originPrice: 299,
			sales: 836,
			tag: '热卖',
			cover: '/static/logo.png'
		},
		{
			id: 2,
			name: '快充数据线套装',
			desc: '1 米和 2 米组合装，办公桌和床头都方便。',
			price: 39,
			originPrice: 59,
			sales: 1280,
			tag: '好评',
			cover: '/static/logo.png'
		},
		{
			id: 3,
			name: '纯棉短袖 T 恤',
			desc: '基础版型，柔软亲肤，适合日常穿搭。',
			price: 79,
			originPrice: 109,
			sales: 642,
			tag: '新品',
			cover: '/static/logo.png'
		},
		{
			id: 4,
			name: '厨房收纳置物架',
			desc: '多层分区，调料、餐具和小家电都能收纳。',
			price: 129,
			originPrice: 169,
			sales: 417,
			tag: '省心',
			cover: '/static/logo.png'
		}
	]

	export default {
		components: {
			ProductCard
		},
		data() {
			return {
				categoryColors: ['#e85d4f', '#2364aa', '#2a9d8f', '#f2a541', '#6c5ce7'],
				serviceTags: [
					{ icon: '正', label: '正品保障' },
					{ icon: '换', label: '极速退换' },
					{ icon: '包', label: '满99包邮' }
				],
				banners: [
					{
						id: 1,
						kicker: 'NEW ARRIVAL',
						title: '夏日焕新季',
						subtitle: '家居、数码、食品好物低至 7 折',
						action: '查看会场',
						color: 'linear-gradient(135deg, #1f2937 0%, #2364aa 100%)'
					},
					{
						id: 2,
						kicker: 'DIGITAL SALE',
						title: '数码生活节',
						subtitle: '耳机、充电器、智能穿戴热卖',
						action: '立即选购',
						color: 'linear-gradient(135deg, #2a9d8f 0%, #2364aa 100%)'
					},
					{
						id: 3,
						kicker: 'FRESH DAILY',
						title: '每日鲜选',
						subtitle: '办公室零食与家庭日用限时优惠',
						action: '领取优惠',
						color: 'linear-gradient(135deg, #e85d4f 0%, #f2a541 100%)'
					}
				],
				categories: [],
				products: fallbackProducts
			}
		},
		computed: {
			displayCategories() {
				return this.categories.length ? this.categories : fallbackCategories
			},
			firstProduct() {
				return this.products[0] || {
					id: '',
					name: '精选商品',
					price: 0
				}
			}
		},
		onLoad() {
			this.loadHomeData()
		},
		methods: {
			async loadHomeData() {
				try {
					const [categories, products] = await Promise.all([
						getCategoryList(),
						getProductList()
					])
					this.categories = this.normalizeCategories(categories)
					this.products = this.normalizeProducts(products)
				} catch (err) {
					console.error('load home data failed', err)
					this.categories = fallbackCategories
					this.products = fallbackProducts
				}
			},
			normalizeCategories(list) {
				const names = ['推荐', '数码', '服饰', '家居', '食品']
				return (list || []).map((item, index) => ({
					...item,
					name: names[index] || item.name,
					icon: fallbackCategories[index] && fallbackCategories[index].icon
				}))
			},
			normalizeProducts(list) {
				const presets = [
					{ name: '无线蓝牙耳机 Pro', desc: '主动降噪，长续航，通勤和运动都适合。', tag: '热卖' },
					{ name: '快充数据线套装', desc: '1 米和 2 米组合装，办公桌和床头都方便。', tag: '好评' },
					{ name: '纯棉短袖 T 恤', desc: '基础版型，柔软亲肤，适合日常穿搭。', tag: '新品' },
					{ name: '厨房收纳置物架', desc: '多层分区，调料、餐具和小家电都能收纳。', tag: '省心' },
					{ name: '每日坚果礼盒', desc: '独立小包装，办公室和家庭都方便。', tag: '精选' },
					{ name: '智能运动手环', desc: '心率监测、睡眠记录、消息提醒一体。', tag: '推荐' }
				]
				const source = list && list.length ? list : fallbackProducts
				return source.map((item, index) => ({
					...item,
					...(presets[index] || {})
				}))
			},
			formatAmount(price) {
				return formatPrice(price)
			},
			handleSearch() {
				uni.showToast({
					title: '搜索功能建设中',
					icon: 'none'
				})
			},
			showTip() {
				uni.showToast({
					title: '暂无新消息',
					icon: 'none'
				})
			},
			goCategory() {
				uni.switchTab({
					url: '/pages/category/category'
				})
			},
			goDetail(id) {
				if (!id) {
					return
				}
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
		background: #f4f6f8;
		box-sizing: border-box;
	}

	.hero {
		padding: 32rpx 24rpx 28rpx;
		background: linear-gradient(180deg, #ffffff 0%, #fff7f4 100%);
	}

	.status-row {
		display: flex;
		align-items: center;
		justify-content: space-between;
		margin-bottom: 26rpx;
	}

	.eyebrow {
		color: #e85d4f;
		font-size: 22rpx;
		font-weight: 700;
		line-height: 30rpx;
		letter-spacing: 0;
	}

	.title {
		color: #1f2937;
		font-size: 46rpx;
		font-weight: 800;
		line-height: 58rpx;
	}

	.header-actions {
		display: flex;
		align-items: center;
		gap: 16rpx;
	}

	.icon-button {
		width: 72rpx;
		height: 72rpx;
		border-radius: 36rpx;
		background: #ffffff;
		color: #1f2937;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 30rpx;
		box-shadow: 0 8rpx 24rpx rgba(31, 41, 55, 0.08);
	}

	.search {
		height: 84rpx;
		border-radius: 42rpx;
		background: #ffffff;
		display: flex;
		align-items: center;
		padding: 0 28rpx;
		box-sizing: border-box;
		box-shadow: 0 10rpx 28rpx rgba(31, 41, 55, 0.08);
	}

	.search-icon {
		color: #6b7280;
		font-size: 34rpx;
		margin-right: 14rpx;
	}

	.search-text {
		color: #8a9099;
		font-size: 28rpx;
	}

	.quick-stats {
		display: grid;
		grid-template-columns: repeat(3, 1fr);
		gap: 14rpx;
		margin-top: 22rpx;
	}

	.quick-stat {
		height: 56rpx;
		border-radius: 28rpx;
		background: rgba(255, 255, 255, 0.78);
		color: #4b5563;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 23rpx;
	}

	.quick-icon {
		color: #e85d4f;
		font-weight: 800;
		margin-right: 8rpx;
	}

	.content {
		padding-top: 22rpx;
	}

	.category-scroll {
		white-space: nowrap;
		padding-bottom: 22rpx;
	}

	.category-track {
		display: inline-flex;
		gap: 16rpx;
		padding: 0 24rpx;
	}

	.category-pill {
		width: 128rpx;
		height: 136rpx;
		border-radius: 16rpx;
		background: #ffffff;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		color: #374151;
		font-size: 24rpx;
		box-shadow: 0 8rpx 20rpx rgba(31, 41, 55, 0.05);
		box-sizing: border-box;
	}

	.category-pill.active {
		color: #e85d4f;
		border: 2rpx solid rgba(232, 93, 79, 0.2);
	}

	.category-icon {
		width: 58rpx;
		height: 58rpx;
		border-radius: 29rpx;
		color: #ffffff;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 25rpx;
		font-weight: 700;
		margin-bottom: 12rpx;
	}

	.banner {
		height: 304rpx;
		margin: 0 24rpx 22rpx;
		border-radius: 18rpx;
		overflow: hidden;
	}

	.banner-item {
		height: 304rpx;
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0 30rpx 0 34rpx;
		box-sizing: border-box;
	}

	.banner-copy {
		flex: 1;
		display: flex;
		flex-direction: column;
		min-width: 0;
	}

	.banner-kicker {
		color: rgba(255, 255, 255, 0.72);
		font-size: 20rpx;
		font-weight: 700;
		line-height: 28rpx;
		letter-spacing: 0;
		margin-bottom: 10rpx;
	}

	.banner-title {
		color: #ffffff;
		font-size: 44rpx;
		font-weight: 800;
		line-height: 54rpx;
		margin-bottom: 8rpx;
	}

	.banner-subtitle {
		color: rgba(255, 255, 255, 0.9);
		font-size: 25rpx;
		line-height: 34rpx;
		max-width: 390rpx;
	}

	.banner-button {
		width: 150rpx;
		height: 50rpx;
		border-radius: 25rpx;
		background: #ffffff;
		color: #1f2937;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 24rpx;
		font-weight: 700;
		margin-top: 18rpx;
	}

	.banner-visual {
		position: relative;
		width: 170rpx;
		height: 170rpx;
		border-radius: 85rpx;
		background: rgba(255, 255, 255, 0.18);
		display: flex;
		align-items: center;
		justify-content: center;
		flex-shrink: 0;
		margin-left: 18rpx;
	}

	.visual-ring {
		position: absolute;
		width: 128rpx;
		height: 128rpx;
		border-radius: 64rpx;
		border: 2rpx solid rgba(255, 255, 255, 0.32);
	}

	.banner-image {
		width: 112rpx;
		height: 112rpx;
	}

	.promo-grid {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 18rpx;
		padding: 0 24rpx;
		margin-bottom: 30rpx;
	}

	.promo-card {
		min-height: 170rpx;
		border-radius: 16rpx;
		padding: 22rpx;
		box-sizing: border-box;
		overflow: hidden;
	}

	.promo-card.flash {
		background: #fff0ed;
	}

	.promo-card.member {
		background: #eef7f5;
	}

	.promo-label {
		color: #6b7280;
		font-size: 22rpx;
		line-height: 30rpx;
		margin-bottom: 10rpx;
	}

	.promo-title {
		height: 76rpx;
		color: #1f2937;
		font-size: 28rpx;
		font-weight: 800;
		line-height: 38rpx;
		overflow: hidden;
	}

	.promo-footer {
		display: flex;
		align-items: center;
		justify-content: space-between;
		margin-top: 12rpx;
	}

	.promo-price {
		color: #e85d4f;
		font-size: 28rpx;
		font-weight: 800;
	}

	.promo-link {
		color: #2364aa;
		font-size: 23rpx;
		font-weight: 700;
	}

	.section-head {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0 24rpx;
		margin-bottom: 18rpx;
	}

	.section-title {
		color: #1f2937;
		font-size: 34rpx;
		font-weight: 800;
		line-height: 44rpx;
	}

	.section-subtitle {
		color: #8a9099;
		font-size: 24rpx;
		line-height: 32rpx;
		margin-top: 4rpx;
	}

	.section-more {
		color: #2364aa;
		font-size: 26rpx;
		font-weight: 700;
	}

	.product-grid {
		display: grid;
		grid-template-columns: repeat(2, 1fr);
		gap: 20rpx;
		padding: 0 24rpx 36rpx;
	}
</style>
