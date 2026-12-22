// Цена задана в целых рублях за одну деталь. Нулевой срок означает
// выдачу со склада в день заказа. Сравнение строк учитывает русский алфавит.
const alphabet = new Intl.Collator("ru");
const natural = n => Number.isSafeInteger(n) && n >= 0;
const text = s => typeof s === "string" && s.trim().length > 0;

// Сначала сравниваем цену. При равной цене выбираем более быструю
// доставку, а при полном равенстве — первое название по алфавиту.
function compare(a, b) {
    return a.price - b.price || a.days - b.days ||
        alphabet.compare(a.supplier, b.supplier);
}

export function selectOffers(offers, limit) {
    if (!Array.isArray(offers) || !natural(limit)) {
        throw new TypeError("Нужны массив предложений и целый срок от 0 дней");
    }

    // Map позволяет хранить ровно одну текущую рекомендацию на деталь.
    // null сохраняет в отчёте позиции, которые не успеют доставить.
    const best = new Map();
    for (const [index, row] of offers.entries()) {
        const {part, supplier, price, days} = row ?? {};
        if (!text(part) || !text(supplier) || !natural(price) || !natural(days)) {
            throw new TypeError(`Ошибка в предложении №${index + 1}`);
        }
        const key = part.trim();
        if (!best.has(key)) best.set(key, null);
        if (days > limit) continue;

        // Новый объект не меняет исходный массив при повторном анализе.
        const candidate = {supplier: supplier.trim(), price, days};
        const current = best.get(key);
        if (!current || compare(candidate, current) < 0) {
            best.set(key, candidate);
        }
    }

    // Преобразуем Map в массив пар для сортировки и подсчёта итога.
    const rows = [...best].sort(([a], [b]) => alphabet.compare(a, b));
    const total = rows.reduce((sum, [, offer]) => sum + (offer?.price ?? 0), 0);
    if (!natural(total)) throw new RangeError("Слишком большая сумма");
    return {rows, total};
}
