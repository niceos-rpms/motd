#!/bin/bash

# Цветовые переменные
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m' # Без цвета

# Функция для вывода заголовков
print_header() {
    echo -e "${CYAN}$1${NC}"
}

# Функция для вывода информации с заголовком и значением
print_info() {
    echo -e "${YELLOW}$1:${NC} $2"
}

# ASCII арт (можно заменить на другой)
print_ascii_art() {
    echo -e "${GREEN}"
    echo "  _   _       _       ____  "
    echo " | \ | | ___ | | ___ |  _ \ "
    echo " |  \| |/ _ \| |/ _ \| | | |"
    echo " | |\  | (_) | | (_) | |_| |"
    echo " |_| \_|\___/|_|\___/|____/ "
    echo -e "${NC}"
}

# Начало MOTD
clear
#print_ascii_art
echo

# Общая информация
print_header "Общая информация"
print_info "Хостнейм" "$(hostname)"
print_info "Версия ядра" "$(uname -r)"
print_info "Дата и время" "$(date)"
print_info "Аптайм" "$(uptime -p)"
print_info "Загрузка системы" "$(uptime | awk -F 'load average:' '{ print $2 }')"

echo

# Информация о памяти
print_header "Память"
print_info "Использовано" "$(free -h | awk '/^Mem:/ {print $3}') / $(free -h | awk '/^Mem:/ {print $2}')"
print_info "Свободно" "$(free -h | awk '/^Mem:/ {print $4}')"
print_info "SWAP" "$(free -h | awk '/^Swap:/ {print $3 " / " $2}')"

echo

# Информация о дисках
print_header "Диски"
df -h --output=source,fstype,size,used,avail,pcent,target |
    awk 'NR==1 || /^\/dev/' | while read line; do
    echo -e "${YELLOW}$line${NC}"
done

echo

# Информация о последних 5 записях журнала
print_header "Последние сообщения системы"
journalctl -n 5 --no-pager | tail -n 5 | while read -r line; do
    echo -e "${MAGENTA}$line${NC}"
done

echo

# Завершение MOTD
echo -e "${GREEN}Добро пожаловать в NiceOS!${NC}"
echo -e " * Официальный сайт:  https://niceos.ru"
echo -e " * Документация:  https://niceos.ru/docs"
echo -e " * Техническая Поддержка:  https://help.niceos.ru"
