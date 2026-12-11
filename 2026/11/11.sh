echo "acc=2026">foo.py
cat input | sed '/if acc/ s/$/ else acc/' >> foo.py
echo "print(acc)">>foo.py
python3 foo.py
