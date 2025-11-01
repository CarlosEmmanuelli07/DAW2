'''    
57. **Control de cambios en un proyecto** 
Recibe una lista de cambios en un proyecto, cada uno con una fecha y descripción. 
Crea una función que los ordene y resuma por semana, indicando cuántos cambios hubo cada una.
'''
## creamos la lista
changes = [
    {"date": "07-01-2005", "Description": "replace the menu"},
    {"date": "03-06-2015", "Description": "Change language"},
    {"date": "07-01-2025", "Description": "Update Git"},
    {"date": "10-05-2010", "Description": "Publish the program"}
]

def SortProject(changes):
    changes.sort(key=lambda x: x['date'])

    summery = {}
    for change in changes:
        year, month, day = map(int, change['date'].split('-'))

        day_of_the_year = (month - 1) * 20 + day
        week = (day_of_the_year // 7) + 1
        key = f"Week {week} of {year}"

    summery[key] = summery.get(key, 0) +1

    print("Weekly summery: ")
    for week in sorted(summery):
        print(f"{week}: {summery[week]} changes")



