function calculate() {
  value1=$1
  value2=$2
  type=$3

  if [[ "$type" == "sum" ]]; then
    sum=$(($value1 + $value2))
    echo "A soma de $value1 com $value2 é igual a $sum"

  elif [[ "$type" == "sub" ]]; then
    sub=$(($value1 - $value2))
    echo "A subtração de $value1 com $value2 é igual a $sub"
    
  elif [[ "$type" == "mult" ]]; then
    mult=$(($value1 * $value2))
    echo "A multiplicação de $value1 com $value2 é igual a $mult"

  else
    echo "A operação de tipo $type não existe."
  fi
}


echo "Digite o tipo do calculo (sum, sub ou mult): "
read type

echo "Digite o primeiro valor: "
read value1

echo "Digite o segundo valor: "
read value2

calculate "$value1" "$value2" "$type"