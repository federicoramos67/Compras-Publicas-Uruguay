# Compras públicas y proveedores | Uruguay en datos

**¿Cuántos proveedores tiene el Estado y cómo se publican sus compras?**

Dos fuentes oficiales permiten entender qué información pública existe sobre los proveedores y las compras del Estado. El proyecto utiliza conteos, porcentajes y cruces sencillos de datos.

## 01 · Registro de proveedores

![Estados de registro](assets/01-rupe.png)

De 118.749 registros, 58.186 figuran activos (49,0%). Un registro no implica actividad comercial ni haber obtenido una adjudicación. Además, 31.270 registros no tienen departamento informado; esa ausencia limita el análisis territorial.

## 02 · Compras del Estado

![Publicaciones y procesos](assets/02-arce.png)

Las 144.560 publicaciones contenidas en el archivo anual incluyen actualizaciones y cancelaciones. Corresponden a 116.934 identificadores OCDS distintos. Ninguna de las dos cifras puede interpretarse como cantidad de contratos ejecutados. Se encontraron 341 fechas de publicación anteriores a 2025, conservadas y documentadas.

## 03 · Vinculación preliminar de fuentes

![Cruce candidato](assets/03-cruce.png)

La coincidencia exploratoria utiliza exclusivamente IDs de proveedor con prefijo `R/` y 12 dígitos, contra identificaciones numéricas de 12 dígitos con país Uruguay en RUPE. Se encontraron 9.973 coincidencias exactas entre 10.009 identificadores candidatos (99,6%). No es una validación jurídica de identidad. El registro es de noviembre de 2026 y no acredita la situación del proveedor en 2025; una ausencia no implica incumplimiento.

## Reproducibilidad

Descargar los originales, sin modificarlos:

- [ARCE: Compras 2025](https://catalogodatos.gub.uy/dataset/arce-datos-historicos-de-compras/resource/cb26fe02-3bc2-4d79-95f3-a9d8d502134a) — `ocds-2025.zip`.
- [RUPE: noviembre 2026](https://catalogodatos.gub.uy/dataset/arce-registro-unico-de-proveedores-del-estado-rupe-2026/resource/5c8f7919-bfaf-4ab0-b2e5-93a951139ab2) — `rupe-noviembre-2026.csv`.
- [Estándar OCDS: publicaciones y registros](https://standard.open-contracting.org/latest/en/primer/releases_and_records/).

```sh
python analizar.py --arce /ruta/ocds-2025.zip --rupe /ruta/rupe-noviembre-2026.csv
python -m unittest -v
python -m pip install -r requirements.txt
python generar_visuales.py
```

[Resultados agregados y huellas SHA-256](resultados.json) · [Código de análisis](analizar.py) · [Pruebas](test_analizar.py)

**Alcance:** análisis descriptivo de registros, publicaciones y coincidencias de datos. No mide el dinero pagado ni identifica delitos. No se publican identificadores individuales, domicilios ni datos originales.

Parte de la serie [Uruguay en datos](https://github.com/federicoramos67/Financial-Crime-Analytics-Uruguay) · Federico Ramos, administrativo y analista de datos junior. Análisis con Python y apoyo de IA.
