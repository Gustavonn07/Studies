function is_age_of_majority() {
  age=$1

  (( age >= 18 ))
}

echo "Digite sua idade: "
read age

if is_age_of_majority "$age"; then
  echo "Maior de idade"
else
  echo "Menor de idade"
fi