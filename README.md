# JSON Sales Processor

Python script to load, validate, and aggregate sales records from a JSON file into a summary report.

## Features
- Safe file loading with handling for missing files (`FileNotFoundError`) and invalid JSON (`JSONDecodeError`).
- Order classification by status (`pago`, `cancelado`, and `pendente`).
- Ignores `pago` records with missing or `None` values to prevent calculation errors.
- Generates a consolidated JSON summary (`total_pago`, `maior_venda`, `quantidade_pagas`, `ticket_medio`, `canceladas`, and `pendentes`).

## Project Structure
- `processar_vendas_v2.py`: main script containing data loading, summary calculation, and output saving.
- `vendas.json`: sample sales input data.

## Usage
```bash
python processar_vendas_v2.py
