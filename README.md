# Latihan Automasi dan CI/CD (Minggu 12 — Standarisasi Coding)

![CI - Code Quality](https://github.com/Uxonice/latihan-ci-cd/actions/workflows/ci.yml/badge.svg)

Repository ini berisi implementasi automasi penegakan standar coding berbasis Python (prinsip *Shift Left*) untuk Pertemuan Minggu ke-12 mata kuliah **Standarisasi Coding**.

## Menjalankan Lint, Format, dan Pengujian Secara Lokal
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pre-commit install

ruff check .
black --check .
pytest --cov=. --cov-report=term-missing --cov-fail-under=80
```

## Ringkasan Pipeline CI (`.github/workflows/ci.yml`)
Pipeline `CI - Code Quality` berjalan otomatis pada setiap `push` ke `main` dan setiap `pull_request` menuju `main` dengan tahapan:
1. Checkout source code & setup Python 3.11 dengan pip cache.
2. Instalasi dependensi terpin dari `requirements.txt`.
3. **Lint (Ruff)**: `ruff check .`
4. **Format Check (Black)**: `black --check .`
5. **Unit Test & Coverage Gate**: `pytest --cov=. --cov-report=xml --cov-fail-under=80`
6. Upload artifact `coverage.xml`.

## Quality Gate & Branch Protection
- **Coverage Threshold Minimum**: `>= 80%` (tercapai `100%` pada seluruh modul).
- **Branch Protection (`main`)**: melarang direct push (`enforce_admins: true`), mewajibkan Pull Request, dan mewajibkan status check `quality` lulus serta *up-to-date* sebelum merge.

## Penyusun
- **Nama:** Ahmad Naufal Yusriyan
- **NIM:** E41251601
- **Golongan:** E
- **Mata Kuliah:** Standarisasi Coding — Politeknik Negeri Jember
