# Лабораторная работа № 3

[Задание](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_fp) · [Исходник отчёта](report.html) · [PDF](report.pdf)

Из каталога `labs/03` запустите `python -m lab_python_fp.process_data`.
Без аргументов программа читает небольшой [пример](sample.json).
Для демонстрации отдельных заданий замените `process_data` на `field`,
`gen_random`, `unique`, `sort`, `print_result` или `cm_timer`.

Полный [набор вакансий преподавателя](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json) можно скачать и обработать в PowerShell.

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/ugapanyuk/BKIT_2021/main/notebooks/fp/files/data_light.json -OutFile data_light.json
python -m lab_python_fp.process_data data_light.json
```

Зарплаты генерируются при запуске. Они не отражают реальные предложения работодателей.
