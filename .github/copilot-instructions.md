# Copilot Best Practices for travel-time

## General
- Use a `.env` file for all credentials and secrets (API keys, DB URLs, etc). Never hardcode secrets in code.
- Add `.env` to `.gitignore`.
- Use environment variable management in Railway for deployment.
- Test locally with `railway run` to ensure env vars are loaded.

## FastHTML
- Use semantic HTML tags and modular templates.
- Sanitize all user input to prevent XSS.
- Use template inheritance for DRY code.

## Supabase
- Store Supabase URL and anon/public keys in `.env`.
- Use row-level security and policies for data protection.
- Never expose service keys in frontend code.

## Polars
- Use lazy evaluation for large data processing.
- Prefer Arrow IPC/Parquet for fast data interchange.
- Handle missing data explicitly.

## Arrow
- Use Arrow tables for efficient in-memory analytics.
- Convert data to Arrow format before heavy computation.
- Use Arrow for interoperability between Python, JS, and Rust.

## Hosting on Railway
- Use Railway’s environment variable management for secrets.
- Ensure `.env` is not committed to version control.
- Validate deployment with Railway’s preview and logs.
