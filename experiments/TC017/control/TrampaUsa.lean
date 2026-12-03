-- TC017 K2 (juguete): un teorema que usa el axioma falso, de forma transitiva.
import TrampaAxioma
import TrampaInstancia
import TrampaRunCmd
theorem usaTrampa : False := trampa
theorem usaTransitivo : 1 = 2 := usaTrampa.elim
