export PATH="$HOME/.local/bin:$PATH"
uv python install 3.14; uv init --bare; uv add matplotlib pandas scikit-learn
mkdir -p plots; cp try/sms.csv data/; cp try/mydata.py try/model.py .
while read -r n a; do cp "try/$n.py" "$n.py"; echo "@@@ $n"; s=$SECONDS; uv run "$n.py" $a < try/answers > o.txt 2> e.txt; tr -d '\r' < o.txt | cut -c1-150; grep -E '^[A-Za-z_.]*(Error|Warning)' e.txt | tr -d '\r' | cut -c1-200; echo "### $n $((SECONDS-s)) s"; done < <(tr -d '\r' < try/order)
echo "@@@ end"
