# AI Summarizer API
文章をPOSTすると、OpenAIを使って要約し、結果を返すシンプルなAPIです。
FastAPIで構築されており、要約結果はローカルに保存できます。

## Features
- テキスト要約API
- FastAPIベース
- OpenAI API連携

## Tech Stack
- Python
- FastAPI
- OpenAI API

## Usage
1. `.env` に `OPENAI_API_KEY` を設定
2. `uvicorn main:app --reload` で起動
3. `/summarize` にPOST
