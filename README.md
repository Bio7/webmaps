# Web maps

A catalog of free web maps (WMS, WMTS, XYZ tiles) with an open license for
[Bio7](https://github.com/Bio7/bio7). In Bio7 open *Preferences > GDAL*, press
**Catalog...** next to the additional web maps and check the maps to add. They
are then offered in *New Georeferenced Image*, as layers of WorldWind and in the
simulation API by their name. New maps of this catalog are available in Bio7
without an update of the application.

## Maps

| Map | Region | License | Attribution |
|---|---|---|---|
| Orthophotos Nordrhein-Westfalen (10 cm) | Nordrhein-Westfalen | [dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0) | © GeoBasis-DE / NRW (dl-de/zero-2-0) |
| Orthophotos Bayern (40 cm) | Bayern | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | © Bayerische Vermessungsverwaltung (www.geodaten.bayern.de), CC BY 4.0 |
| Orthophotos Brandenburg and Berlin (20 cm) | Brandenburg, Berlin | [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0) | © GeoBasis-DE/LGB, dl-de/by-2-0; © Geoportal Berlin, dl-de/by-2-0 |
| True orthophotos Berlin 2024 (20 cm) | Berlin | [dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0) | © Geoportal Berlin / Digitale farbige TrueOrthophotos 2024 (dl-de/zero-2-0) |
| Orthophotos Niedersachsen (20 cm) | Niedersachsen | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | LGLN ({year}), CC BY 4.0 |
| Orthophotos Sachsen (20 cm) | Sachsen | [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0) | © GeoSN (Geodaten Sachsen), dl-de/by-2-0 |
| Orthophotos Thüringen (20 cm) | Thüringen | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | © GDI-Th, CC BY 4.0 |
| Orthophotos Rheinland-Pfalz (20 cm) | Rheinland-Pfalz | [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0) | ©GeoBasis-DE / LVermGeoRP ({year}), dl-de/by-2-0, http://www.lvermgeo.rlp.de |
| Orthophotos Mecklenburg-Vorpommern (20 cm) | Mecklenburg-Vorpommern | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | © GeoBasis-DE/M-V {year}, CC BY 4.0 |
| Orthophotos Hessen (20 cm) | Hessen | [free use without conditions (§ 24 HVGG)](https://www.geoportal.hessen.de/mediawiki/images/a/aa/Nutzungsbedingungen.pdf) | © Hessische Verwaltung für Bodenmanagement und Geoinformation (HVBG) |
| Orthophotos Baden-Württemberg (20 cm) | Baden-Württemberg | [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0) | LGL-BW ({year}) Datenlizenz Deutschland - Namensnennung - Version 2.0, www.lgl-bw.de |
| Orthophotos Schleswig-Holstein (20 cm) | Schleswig-Holstein | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | © GeoBasis-DE/LVermGeo SH/CC BY 4.0 |
| Orthophotos Saarland 2023 (20 cm) | Saarland | [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0) | © GeoBasis DE/LVGL-SL ({year}), dl-de/by-2-0 |
| Orthophotos Bremen 2023 (20 cm) | Bremen | [CC BY](https://creativecommons.org/licenses/by/4.0/) | Landesamt GeoInformation Bremen, CC BY |

`{year}` in an attribution is replaced by the current year when the map is added
(several licenses ask for the year of the data retrieval).

Not included (as of 2026-12-31): Hamburg (its orthophoto WMS mixes in satellite
images with a closed license) and Sachsen-Anhalt (the open data WMS was
unavailable).

## Adding a map

A map is added only if its license allows the use in Bio7 (viewing, images with
the map, publications with the attribution): an open license such as CC BY 4.0,
CC0, Datenlizenz Deutschland (dl-de/by-2-0, dl-de/zero-2-0) or terms without
conditions. Take the license and the attribution from the provider (for a WMS:
`Fees` and `AccessConstraints` of its GetCapabilities) and check them.

Each map in `catalog.json`:

| Field | Meaning |
|---|---|
| `id` | A unique id (e.g. `de-nw-dop`: country, region, product) |
| `name` | The name in Bio7 (in the list of the maps and in the simulation API) |
| `region`, `category` | Shown and searched in the catalog dialog |
| `address` | WMS: `https://server/wms?SERVICE=WMS&VERSION=1.3.0&LAYERS=<layer>&CRS=EPSG:25832&FORMAT=image/jpeg` (Bio7 requests the coordinate system of the image if the WMS offers it); XYZ: `https://server/{z}/{x}/{y}.png`; WMTS: the address of `WMTSCapabilities.xml` |
| `attribution` | Shown on the images and maps, as the license asks |
| `license`, `licenseUrl` | The license and its text |
| `zoom` | The finest pixel size as zoom level of Web Mercator (18: about 0.4 m, 19: 0.2 m, 20: 0.1 m in Central Europe) |
| `homepage` | The page of the provider |

`python3 check.py [id ...]` checks the fields and that every WMS answers with
an image; GitHub runs it on every push and once a month.

## License

The catalog and the scripts: [EPL-2.0](LICENSE). The maps are not part of this
repository: each one is provided by its provider under its own license (see the
table).
