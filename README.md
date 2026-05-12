Piltide eksport PlutoFst

1.	Lae PlutoF platvormilt alla projekti kõik andmed .json faili kujul.
2.	Ava loodud Pythoni skripti json_extract.py, kus sisesta input_file muutujasse json faili asukoha ja output_file muutujasse väljundfaili sihtkoha ja nime ning käivita skript.
3.	Skript eraldab andmetest tulbad material_samples..name (ID), interacting_object.name (Plant), measurements..value (Disease) ja download..link (Image) ja tekitab iga pildi kohta ühe rea.
4.	Lisaks eemaldab kirjed, millel puudub pilt või taimehaigus ja eemaldab peremeestaime nimetusest sordi nimetuse.
5.	(Vajadusel täidab taimehaiguse järgi read, millel puudub peremeestaime nimetus).
6.	Väljundiks on PestSpace_extracted.csv fail.
7.	Ava Pythoni skript images_downoad.py ja pane input_file muutujasse eelmise skripti väljundfaili PestSpace_extracted.csv asukoht.
8.	Skript laeb alla kõik pildid ja jagab need taime ja haiguse järgi vastavatesse kaustadesse.
