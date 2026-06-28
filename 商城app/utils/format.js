export function formatPrice(value) {
	const numberValue = Number(value || 0)
	return numberValue.toFixed(2)
}
