say() { echo "@@@ $1"; }
t() { say "$*"; s=$SECONDS; uv run "$@" > o.txt 2> e.txt; c=$?; tr -d '\r' < o.txt | cut -c1-170 | head -40; [ $c = 0 ] || { echo "EXIT $c"; tr -d '\r' < e.txt | tail -4 | cut -c1-300; }; echo "### $((SECONDS-s)) s"; }
say shell; which nano uv git; uname -s; uv --version
printf 'export OPENAI_API_KEY="sk-aaaaaaaaaaaaaaaaaaaaaaaaaaaa"\n' > ~/.bash_profile
say profile; bash --login -i -c 'echo length ${#OPENAI_API_KEY}; env -u OPENAI_API_KEY uv run --no-project try/ex29.py 2>&1 | tail -1' 2>/dev/null
source ~/.bash_profile
uv python install 2>&1 | tail -1; uv init --bare 2>&1
for p in "requests numpy" pytest openai chromadb streamlit; do say "uv add $p"; s=$SECONDS; uv add $p > o.txt 2>&1; echo "exit $?"; tail -2 o.txt; echo "### $((SECONDS-s)) s"; done
cp try/*.py . ; rm zfake.py
for f in ex27 ex28 ex29; do t $f.py; done
export OPENAI_BASE_URL=http://127.0.0.1:8099/v1 ANONYMIZED_TELEMETRY=False
(uv run try/zfake.py > fake.txt 2>&1 &) ; sleep 4
for f in ex30 ex31 ex33 ex35; do t $f.py; done
printf 'My name is Sam.\nquit\n' > in.txt; say ex34; uv run ex34.py < in.txt | tr -d '\r' | tail -3
t prompts.py; t pytest -q test_prompts.py; t check_corpus.py data/handbook.txt; t ex42.py; t ex38.py; t ex39.py; t ex40.py
cp try/labeled.csv data/; t ex41.py; t ex46.py; t ex43.py; t ex44.py
printf 'Hi\n/quiz\n1\n2\n3\n/quit\n' > in.txt; say study; uv run study.py < in.txt | tr -d '\r' | tail -5
t ex47.py; t ex48.py; cp try/sentences.npy .; t ex49.py "¿Qué puedo cocinar?"; t ex50.py; t build_index.py; cp try/index.npy try/chunks.json .
t ex51.py; t search.py boat; t ex52.py "How do I get to the hospital?"; t ex53.py; t ex55.py; t evaluate.py data/golden_handbook.csv
printf 'boat?\n\n' > in.txt; say ask; uv run ask.py < in.txt | tr -d '\r' | tail -3
t ex54.py; t ex54.py; for f in ex58 ex59 ex60 ex61 ex62 ex63; do t $f.py; done
t app_check.py
say "streamlit server"; (uv run streamlit run app.py --server.headless true > st.txt 2>&1 &); sleep 12; curl -s -o /dev/null -w "%{http_code}\n" http://localhost:8501; head -5 st.txt
t pytest -q test_conversation.py; t ex66.py; cp data/golden_handbook.csv golden.csv; t project1.py; t project2.py; t project4.py; t ex67.py
printf 'pillow?\n\n' > in.txt; say main; uv run main.py < in.txt | tr -d '\r' | tail -3
say "git"; git config user.email a@b.c; git config user.name x; git switch -q -c a50; git add -A 2> /dev/null; git commit -qm x; git status --short | head; git check-ignore usage.csv chroma .venv
git clone -q --branch a50 . ../check; cd ../check; printf 'tent?\n\n' > in2.txt; say clone; uv run main.py < in2.txt 2>&1 | tr -d '\r' | tail -3; git grep -E "sk-[A-Za-z0-9_-]{30}" | head -3; cd - > /dev/null; rm -rf ../check; ls -d ../check
unset OPENAI_BASE_URL; say missing; env -u OPENAI_API_KEY uv run ex30.py 2>&1 | tail -1 | cut -c1-160
say end
