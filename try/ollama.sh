choco install ollama -y --no-progress > c.txt 2>&1; tail -3 c.txt
export PATH="$PATH:$LOCALAPPDATA/Programs/Ollama:/c/Users/runneradmin/AppData/Local/Programs/Ollama"; which ollama; ollama --version
(ollama serve > ol.txt 2>&1 &); sleep 6; ollama pull gemma3:1b 2>&1 | tail -1
(uv run try/zfake.py > fake2.txt 2>&1 &); sleep 3
export OPENAI_API_KEY=x OPENAI_BASE_URL=http://127.0.0.1:8099/v1; uv run ex65.py 2>&1 | tr -d '\r' | cut -c1-200
