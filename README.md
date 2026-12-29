# Proyecto-Final-Compu
**Análisis del ciclo solar con datos de manchas desde 1749**

Sebastian Torres RUT=21.605.743-0, Física Computacional II

**Objetivo**

Encontrar cada cuántos años se repite el ciclo solar, usando la cantidad de manchas solares de cada mes.

**Datos**

Se obtuvieron de SILSO, del Observatorio Real de Bélgica: https://www.sidc.be/SILSO/datafiles. Son los promedios mensuales de manchas solares desde 1749 hasta 2026.

**Desarrollo**

- Se graficaron los datos y se suavizaron con un promedio de 13 meses, porque tenían mucho ruido. Se usó el método que describe Hathaway (2015): https://doi.org/10.1007/lrsp-2015-4.
- Se buscaron los mínimos para saber dónde empieza y termina cada ciclo.
- Se comprobó el resultado con la transformada de Fourier.

**Resultados**

- Se encontraron 24 ciclos completos.
- Duran en promedio 11,03 ± 0,24 años.
- El más corto dura 9,0 años y el más largo 13,6.
- El período principal según Fourier es de 11,1 años, así que ambos métodos dan cerca de 11 años.

**Archivos**

- Main.ipynb: desarrollo y gráficos.
- funciones.py: funciones usadas.
- Data: datos de manchas solares.

**Próximos pasos**

Se está buscando qué más se puede concluir o inferir a partir de estos datos, por ejemplo, si los ciclos con más manchas llegan más rápido a su máximo (efecto Waldmeier).

**Referencias**

- Hathaway, D. H. (2015). The Solar Cycle. Living Reviews in Solar Physics, 12. https://doi.org/10.1007/lrsp-2015-4
- WDC-SILSO, Royal Observatory of Belgium, Brussels. Sunspot Number. https://doi.org/10.24414/qnza-ac80 (licencia CC BY-NC 4.0)
