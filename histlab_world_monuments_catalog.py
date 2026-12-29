"""World Monuments Catalog."""
from dataclasses import dataclass

@dataclass
class Monument:
    name:str; city:str; country:str; year_built:int; height_m:float; material:str; style:str
    def age(self,year=2026): return year-self.year_built

MONUMENTS=[
 Monument("Great Pyramid of Giza","Giza","Egypt",-2560,146.6,"Limestone","Ancient Egyptian"),
 Monument("Colosseum","Rome","Italy",80,48.0,"Travertine","Roman"),
 Monument("Hagia Sophia","Istanbul","Turkey",537,55.6,"Brick/stone","Byzantine"),
 Monument("Leaning Tower of Pisa","Pisa","Italy",1372,57.0,"Marble","Romanesque"),
 Monument("Taj Mahal","Agra","India",1653,73.0,"White marble","Mughal"),
 Monument("Eiffel Tower","Paris","France",1889,330.0,"Iron","Industrial"),
 Monument("Statue of Liberty","New York","USA",1886,93.0,"Copper","Neoclassical"),
 Monument("Big Ben (Elizabeth Tower)","London","England",1859,96.0,"Limestone","Gothic Revival"),
 Monument("Sydney Opera House","Sydney","Australia",1973,65.0,"Concrete","Expressionist"),
 Monument("Burj Khalifa","Dubai","UAE",2010,828.0,"Concrete/steel","Modern"),
 Monument("Christ the Redeemer","Rio de Janeiro","Brazil",1931,38.0,"Soapstone","Art Deco"),
 Monument("Parthenon","Athens","Greece",-432,13.7,"Marble","Classical Greek"),
 Monument("St Basil's Cathedral","Moscow","Russia",1561,65.0,"Brick","Russian Orthodox"),
 Monument("Qutub Minar","Delhi","India",1193,72.5,"Red sandstone","Indo-Islamic"),
]

def tallest(n=5):
    return sorted(MONUMENTS,key=lambda m:m.height_m,reverse=True)[:n]

def oldest(n=5):
    return sorted(MONUMENTS,key=lambda m:m.year_built)[:n]

def by_country(country):
    return [m.name for m in MONUMENTS if country.lower()==m.country.lower()]

def by_material(material):
    return [m.name for m in MONUMENTS if material.lower() in m.material.lower()]

def height_ratio(a,b):
    return a.height_m/b.height_m

def average_height():
    return sum(m.height_m for m in MONUMENTS)/len(MONUMENTS)

def main():
    print("="*68); print("WORLD MONUMENTS CATALOG"); print("="*68)
    for m in sorted(MONUMENTS,key=lambda x:x.year_built):
        yr=f"{abs(m.year_built)} BC" if m.year_built<0 else str(m.year_built)
        print(f"  {m.name:30} {m.city:14} {yr:>8}  {m.height_m:>6} m  {m.style}")
    print(f"\nAverage height: {average_height():.1f} m")
    print("\nTallest monuments:")
    for m in tallest(): print(f"  {m.name}: {m.height_m} m ({m.country})")
    print("\nOldest monuments:")
    for m in oldest(3): print(f"  {m.name}: age {m.age()} years")
    print("\nMonuments in India:",by_country("India"))
    print("Marble monuments:",by_material("marble"))
    burj=[m for m in MONUMENTS if "Burj" in m.name][0]
    eiffel=[m for m in MONUMENTS if "Eiffel" in m.name][0]
    print(f"\nBurj Khalifa is {height_ratio(burj,eiffel):.2f}x the Eiffel Tower height")

if __name__=="__main__":
    main()

def monuments_by_style():
    """List distinct architectural styles."""
    return sorted(set(m.style for m in MONUMENTS))

def monuments_built_between(a,b):
    return [m.name for m in MONUMENTS if a<=m.year_built<=b]

def monuments_summary():
    print("\n--- Monuments Summary ---")
    print(f"  Architectural styles ({len(monuments_by_style())}): {', '.join(monuments_by_style())}")
    print(f"  Built 1800-1999: {', '.join(monuments_built_between(1800,1999))}")
    print(f"  Built before AD 1: {', '.join(monuments_built_between(-3000,0))}")
    countries=sorted(set(m.country for m in MONUMENTS))
    print(f"  Countries: {len(countries)} - {', '.join(countries)}")
    shortest=min(MONUMENTS,key=lambda m:m.height_m)
    print(f"  Shortest in catalog: {shortest.name} ({shortest.height_m} m)")

if __name__=="__main__":
    monuments_summary()
