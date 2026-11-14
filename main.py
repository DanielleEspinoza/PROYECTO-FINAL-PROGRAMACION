# PRUEBA TEMPORAL de la parte A (Danielle). Borrar cuando C haga el menú real.
from datetime import date

from kpop.modelos.concierto import Concierto
from kpop.modelos.entrada import EntradaFactory
from kpop.excepciones import TipoEntradaInvalidoError

print("=== 1. Concierto ===")
bts = Concierto("K001", "BTS World Tour 2027 (방탄소년단)", "BTS", date(2027, 3, 14),
                "Estadio Nacional - San José", 8000, 400, 95.00, 320.00)
print(bts)
print(repr(bts))

print("\n=== 2. Entradas con la fábrica ===")
normal = EntradaFactory.crear_entrada("normal", bts)
vip = EntradaFactory.crear_entrada("Vip", bts)
print(normal)
print(vip)

print("\n=== 3. Tipo inválido ===")
try:
    EntradaFactory.crear_entrada("platinum", bts)
except TipoEntradaInvalidoError as e:
    print("Error capturado:", e)

print("\n=== 4. Métodos de venta ===")
print("¿Ya pasó?", bts.ya_paso())
print("¿Hay stock para 2 normales y 1 VIP?", bts.hay_stock(2, 1))
bts.vender(2, 1)
print("Después de vender:", bts)
print("Vendidas -> normales:", bts.vendidas_normales, "| VIP:", bts.vendidas_vip)

print("\n=== 5. Caso Daniela (K007 solo tiene 3 VIP) ===")
aespa = Concierto("K007", "aespa SYNK Hyper Line", "aespa", date(2027, 4, 18),
                  "Movistar Arena - Santiago", 4000, 3, 75.00, 230.00)
print("¿Hay stock para 4 VIP?", aespa.hay_stock(0, 4))

print("\n=== 6. Concierto pasado y orden por fecha ===")
red_velvet = Concierto("K015", "Red Velvet R to V", "Red Velvet", date(2025, 11, 30),
                       "Movistar Arena - Bogotá", 3000, 150, 68.00, 200.00)
print("¿Red Velvet ya pasó?", red_velvet.ya_paso())
print("Ordenados por fecha:", sorted([bts, aespa, red_velvet]))
print("¿bts == otro K001?", bts == Concierto("K001", "x", "x", date(2027, 1, 1), "x", 1, 1, 1, 1))