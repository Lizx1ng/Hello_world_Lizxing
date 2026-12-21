if [ $# -lt 2 ]; then
    echo "Ошибка: недостаточно входящих данных. Нужно 2 аргумента: имя гена и уровень экспрессии."
    exit 1
fi

GENE_NAME="$1"
EXPRESSION_LEVEL="$2"

echo "Экспрессия гена $GENE_NAME составляет $EXPRESSION_LEVEL единиц"
Пояснение: