# JSON ↔ CSV ↔ SQL Offline Studio | 离线 JSON/CSV/SQL 转换工具

[![Live Tool](https://img.shields.io/badge/Live%20Web%20Tool-100%25%20Offline-2563eb?style=for-the-badge)](https://creekyank.github.io/json-csv-sql-offline-studio/)
[![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20Creator-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/creekyank)

Convert nested JSON to flattened CSV, CSV to typed JSON, and generate escaped PostgreSQL/MySQL/SQLite `INSERT INTO` statements — **100% locally in your browser with zero server uploads**.

- **Try Free Online**: https://creekyank.github.io/json-csv-sql-offline-studio/
- **More Offline Toolkits (Ko-fi Shop)**: https://ko-fi.com/creekyank/shop

## Features
- **Nested JSON Flattener (`JSON → CSV`)**: Dot-notation flattening (`customer.name`, `customer.country`) with RFC-4180 CSV quoting.
- **Typed `CSV → JSON`**: Automatic boolean & numeric inference without external libraries.
- **SQL `INSERT` Generator**: Supports PostgreSQL/SQLite double-quote identifiers and MySQL backtick identifiers with SQL single-quote escaping (`O''Connor`).
- **JSON Validator, Formatter & Minifier**: Instant syntax checking & one-click download.
- **Zero Cloud Tracking**: Single HTML file with zero external scripts or network calls.

## Tests
```bash
python -m unittest discover -v
```

## License
MIT
