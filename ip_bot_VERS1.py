#VERSION 1
import ipaddress
import socket
import requests
import folium

ip = input("Введите Ip-адресс:")

try:
    ip_obj = ipaddress.ip_address(ip)
    print(f"IP: {ip}")
    print(f"Версия: IPv{ip_obj.version}")
    print(f"Публичный: {ip_obj.is_global}")
    print(f"Приватный: {ip_obj.is_private}")
except ValueError:
    print("Некорректный IP-адрес")
    exit()

try:
    ptr = socket.gethostbyaddr(ip)
    print(f"Обратная DNS-запись:{ptr[0]}")
except socket.herror:
    print("Обратная DNS-запись: отсутствует")

try:
    resp = requests.get(f"https://ipinfo.io/{ip}/json", timeout=5)
    data = resp.json()
    print(f"Страна: {data.get('country')}")
    print(f"Регион: {data.get('region')}")
    print(f"Город: {data.get('city')}")
    print(f"Почтовый индекс: {data.get('postal')}")
    print(f"Наименование хоста: {data.get('hostname')}")
    print(f"Провайдер: {data.get('org')}")
    print(f"Локация (широта,долгота): {data.get('loc')}")
    print(f"Часовой пояс: {data.get('timezone')}")

    # Получаем карту
    loc = data.get('loc')
    if loc:
        lat, lon = map(float, loc.split(','))
        m = folium.Map(location=[lat,lon], zoom_start=10)
        folium.Marker(
            [lat,lon],
            popup=f"IP: {ip}<br>"
                f"{data.get('city','')},"
                f"{data.get('region','')},"
                f"{data.get('country','')}",
            tooltip="Местоположение IP"
        ).add_to(m)
        m.save('ip_location_map.html')
        print("Карта сохранена в файл ip_location_map.html")
    else:
        print("Координаты не найдены, карта не создана")
    
except Exception as e:
    print(f"Ошибка при получении геолокации: {e}")

# Проверка портов 
def scan_ports(ip,ports,timeout=0.5):
    print("\nПроверка популярных портов:")
    open_ports = []
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            try:
                result = sock.connect_ex((ip, port))
                if result == 0:
                    open_ports.append(port)
                    print(f"Порт {port} открыт")
            except Exception:
                pass
    if not open_ports:
        print("Открытых популярных портов не найдено")
    return open_ports

popular_ports = [21, 22, 23, 53, 80, 110, 143, 443, 3306, 3389]
scan_ports(ip, popular_ports)