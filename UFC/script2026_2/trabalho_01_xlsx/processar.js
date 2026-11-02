
const XLSX = require("xlsx");
const fs = require("fs");

const archive = XLSX.readFile("data/produtos.xlsx");
const sheets = archive.Sheets["Sheet1"];
const products = XLSX.utils.sheet_to_json(sheets);

let productsTotal = 0;
let productsToAdd = 0;

products.forEach(product => {
  const totalValue = product["Preço"] * product["Quantidade"];

  product["Valor Total"] = totalValue;

  if (product["Quantidade"] < 5) {
    product["Situação"] = "Repor";
    productsToAdd++;
  } else {
    product["Situação"] = "OK";
  }

  productsTotal += totalValue;
})

console.log("Processamento concluído!");
console.log(`Valor total do estoque: R$ ${productsTotal.toFixed(2)}`);
console.log(`Produtos que precisam de reposição: ${productsToAdd}`);

const newSheet = XLSX.utils.json_to_sheet(products);
const newArchive = XLSX.utils.book_new();

XLSX.utils.book_append_sheet(newArchive, newSheet, "Results");

fs.mkdirSync("result");
XLSX.writeFile(newArchive, "result/resultado.xlsx");
