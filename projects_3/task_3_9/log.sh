FILE_PATH="./system.log"
ERROR_CODE=1

if [ -f "$FILE_PATH" ]; then
    echo "Лог-файл найден."
else
    echo "Ошибка: файл не существует."
fi

case $ERROR_CODE in
    0)
        echo "Статус: ошибок нет."
        ;;
    1)
        echo "Статус: предупреждение (код 1)."
        ;;
    2)
        echo "Статус: критическая ошибка (код 2)."
        ;;
    *)
        echo "Статус: неизвестный код ошибки ($ERROR_CODE)."
        ;;
esac