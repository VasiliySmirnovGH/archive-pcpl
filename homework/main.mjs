import {readFile} from "node:fs/promises";
import {selectOffers} from "./selection.mjs";

// Первые два аргумента Node.js — пути к интерпретатору и сценарию.
// По умолчанию берём соседний файл, независимо от рабочего каталога.
const [, , file = new URL("./offers.json", import.meta.url), days = "3"] = process.argv;

try {
    if (!/^\d+$/.test(days)) throw new Error("Срок должен быть целым числом от 0");
    // await приостанавливает этот модуль до завершения чтения файла.
    const contents = await readFile(file, "utf8");
    const {rows, total} = selectOffers(JSON.parse(contents), Number(days));
    console.log(`Допустимый срок в днях: ${days}`);
    for (const [part, offer] of rows) {
        if (offer === null) {
            console.log(`${part} — нет поставки в срок`);
            continue;
        }
        const {supplier, price, days: delivery} = offer;
        console.log(`${part} — ${supplier}, ${price} руб., ${delivery} дн.`);
    }
    console.log(`За доступные позиции: ${total} руб.`);
} catch (error) {
    // Ненулевой код позволяет использовать сценарий из других программ.
    console.error("Ошибка:", error.message);
    process.exitCode = 1;
}
