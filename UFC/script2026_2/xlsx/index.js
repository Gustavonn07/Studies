const XLSX = require("xlsx");

const archive = XLSX.readFile("vendas.xlsx");
const sheets = archive.Sheets["Vendas 2026"];
const sales = XLSX.utils.sheet_to_json(sheets);

let acc = 0;

let rich_sales = [];

sales.map((sale) => {
  if (sale["Preço Unit. (R$)"] > 300) {
    acc += sale["Preço Unit. (R$)"];
    rich_sales.push(sale);
  }
});

console.log((acc / rich_sales.length).toFixed(2));
