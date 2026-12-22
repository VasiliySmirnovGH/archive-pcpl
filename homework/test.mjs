import test from "node:test";
import assert from "node:assert/strict";
import {selectOffers} from "./selection.mjs";

const base = {part: "Ось", supplier: "Бор", price: 50, days: 2};

test("На границе срока предложение доступно", () => {
    const late = {...base, price: 10, days: 3};
    assert.equal(selectOffers([late, base], 2).total, 50);
    assert.deepEqual(selectOffers([base], 1).rows, [["Ось", null]]);
});

test("Цена, срок и алфавит определяют победителя", () => {
    const rows = [base, {...base, supplier: "Альфа"},
        {...base, days: 3}, {...base, days: 1, price: 60}];
    assert.equal(selectOffers(rows, 3).rows[0][1].supplier, "Альфа");
    assert.equal(selectOffers([base, {...base, days: 1}], 3).rows[0][1].days, 1);
});

test("Пустой список, бесплатная деталь и неверные данные", () => {
    assert.deepEqual(selectOffers([], 0), {rows: [], total: 0});
    assert.equal(selectOffers([{...base, price: 0}], 2).total, 0);
    assert.throws(() => selectOffers([null], 1), /№1/);
    assert.throws(() => selectOffers([{...base, price: -1}], 1), /№1/);
    assert.throws(() => selectOffers([], -1), TypeError);
});
