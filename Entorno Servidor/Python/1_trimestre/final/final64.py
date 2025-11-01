weather = [
    {
        "city": "Madrid",
        "coords": {"lat": 40.4168, "lon": -3.7038},
        "alerts": [{"code": "UV", "level": "moderate"}],
        "daily": [
            {
                "date": "2025-03-10",
                "temp": {"min": 6.0, "max": 17.5},
                "humidity": 55,
                "wind_kmh": 18,
                "precip_mm": 0.0,
                "condition": "Clear",
                "hourly": [
                    {"time": "2025-03-10T09:00", "temp": 10.2, "pop": 0.05},
                    {"time": "2025-03-10T12:00", "temp": 16.8, "pop": 0.00},
                    {"time": "2025-03-10T18:00", "temp": 14.1, "pop": 0.10}
                ]
            },
            {
                "date": "2025-03-11",
                "temp": {"min": 7.5, "max": 16.0},
                "humidity": 62,
                "wind_kmh": 22,
                "precip_mm": 1.6,
                "condition": "Rain",
                "hourly": [
                    {"time": "2025-03-11T09:00", "temp": 9.8, "pop": 0.60},
                    {"time": "2025-03-11T12:00", "temp": 14.5, "pop": 0.70},
                    {"time": "2025-03-11T18:00", "temp": 12.2, "pop": 0.40}
                ]
            },
            {
                "date": "2025-03-12",
                "temp": {"min": 8.0, "max": 18.2},
                "humidity": 50,
                "wind_kmh": 19,
                "precip_mm": 0.0,
                "condition": "Partly Cloudy",
                "hourly": [
                    {"time": "2025-03-12T09:00", "temp": 11.2, "pop": 0.10},
                    {"time": "2025-03-12T12:00", "temp": 17.2, "pop": 0.10},
                    {"time": "2025-03-12T18:00", "temp": 15.0, "pop": 0.05}
                ]
            }
        ]
    },
    {
        "city": "Barcelona",
        "coords": {"lat": 41.3874, "lon": 2.1686},
        "alerts": [],
        "daily": [
            {
                "date": "2025-03-10",
                "temp": {"min": 9.0, "max": 18.0},
                "humidity": 60,
                "wind_kmh": 28,
                "precip_mm": 0.0,
                "condition": "Clear",
                "hourly": [
                    {"time": "2025-03-10T09:00", "temp": 12.5, "pop": 0.00},
                    {"time": "2025-03-10T12:00", "temp": 17.1, "pop": 0.05}
                ]
            },
            {
                "date": "2025-03-11",
                "temp": {"min": 10.2, "max": 19.3},
                "humidity": 58,
                "wind_kmh": 35,
                "precip_mm": 10.0,
                "condition": "Windy",
                "hourly": [
                    {"time": "2025-03-11T09:00", "temp": 13.0, "pop": 0.10},
                    {"time": "2025-03-11T12:00", "temp": 18.6, "pop": 0.10}
                ]
            },
            {
                "date": "2025-03-12",
                "temp": {"min": 11.0, "max": 17.0},
                "humidity": 70,
                "wind_kmh": 20,
                "precip_mm": 3.4,
                "condition": "Rain",
                "hourly": [
                    {"time": "2025-03-12T09:00", "temp": 12.0, "pop": 0.65},
                    {"time": "2025-03-12T12:00", "temp": 15.2, "pop": 0.75}
                ]
            }
        ]
    }
]

def RanyDays(city):
    l = []
    # Recorremos la lista en busca de ciudad y el dia.
    for city in weather:
        for day in city.get("daily"):
            # Realizamos el condicional sobre la lista de dia que es donde se almacena la precipitación
            if day.get("precip_mm") > 0:
                # Despues añadimos la ciudad y la fecha a la lista con tuplas
                l.append((city.get("city"), day.get("date")))
    return l

print(RanyDays(weather))

def WindyDaysCity(city):
    l = []
    # Iteramos sobre la lista inicial para tener la ciudad y la velocidad del viento
    for city in weather:
        for day in city.get("daily"):
            # realizamos la comprarción para la velocidad del viento superior e igual a 30km/h
            if day.get("wind_kmh") >= 30:
                l.append(city.get("city"))
    return l

print(WindyDaysCity(weather))

'''
def AlertsPerCity(city):
    d = {}
    for city in weather:
        for alert in city.get("alert"):
            if not d.get(alert.get("code")):
                d[city.get(city)]

print(AlertsPerCity(weather))'''

def GiveAvailableCities(weather):
    # Tienen prioridad los Dic. SIEMPRE PONER EL CONSTRUCTOR
    s = set()
    for name in weather:
        if not name.get("city") in s:
            s.add(name.get("city"))
    return s
print(GiveAvailableCities(weather))

def GetMaxTemperature(city):
    d = {}
    for city in weather:
        for day in city.get("daily"):
            if not d.get(city.get("city")):
                d[city.get("city")] = day.get("temp").get("min")
            else:
                d[city.get("city")] = d[city.get("city")] + day.get("temp").get("min")
    return d

print(GetMaxTemperature(weather))
