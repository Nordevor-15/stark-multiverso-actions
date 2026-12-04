import unittest
from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    eliminar_heroe,
    universos
)

class TestMultiverso(unittest.TestCase):

    def test_universo_spiderman(self):
        self.assertEqual(contar_heroes("Tierra-120703"), 2)

    # Restaurar los datos antes de cada prueba
    def setUp(self):
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Asgard": ["Thor", "Loki", "Heimdall"],
            "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Anciano"]
        })

    def test_universo_mistico(self):
        self.assertEqual(contar_heroes("Tierra-Mística"), 3)
    
    def test_contar_heroes(self):
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_universo_asgard(self):
        self.assertEqual(contar_heroes("Tierra-Asgard"), 3)

    def test_obtener_heroes(self):
        self.assertIn("Thor", obtener_heroes("Tierra-616"))

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")
        self.assertTrue(existe_heroe("Tierra-616", "Hawkeye"))

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_universo_inexistente(self):
        self.assertEqual(obtener_heroes("Tierra-999"), [])
    def test_universo_aracnida(self):
        self.assertEqual(contar_heroes("Tierra-Arácnida"), 2)
        
        # Eliminar un héroe existente
    def test_eliminar_heroe(self):
        self.assertTrue(eliminar_heroe("Tierra-616", "Thor"))
        self.assertFalse(existe_heroe("Tierra-616", "Thor"))

    # Intentar eliminar un héroe dos veces
    def test_eliminar_dos_veces(self):
        eliminar_heroe("Tierra-616", "Thor")
        self.assertFalse(eliminar_heroe("Tierra-616", "Thor"))

    # Eliminar un héroe de un universo inexistente
    def test_eliminar_universo_inexistente(self):
        self.assertFalse(eliminar_heroe("Tierra-999", "Thor"))

if __name__ == "__main__":
    unittest.main()