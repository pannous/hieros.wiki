git fetch --all
git pull
alias sed=gsed #on mac

# ONLY NEW ONES last 3 days vs ALL!
# for f in `ls *.md`; do
for f in `find . -maxdepth 1 -mtime -3`; do
 sed -i 's/\s*$/  /g' $f
 sed -i 's/<>/⇔/g' $f
 sed -i 's/<-/⇦/g' $f
 sed -i 's/->/⇨/g' $f
 sed -i 's/QED/☑/g' $f
 sed -i 's/qed/☑/g' $f
 sed -i 's/\^2/²/g' $f
 sed -i 's/~/⋍/g' $f
 sed -i 's/^  $//' $f
 sed -i 's/-⇨/-->/g' $f
 sed -i 's/\[\[\(.*?\)\]\]/[\1](\1)/g' $f #gehtnet => use js
done
# ./repair-links.js not necessary?
git commit -a --allow-empty-message -m '⇔'
git push

# broken-link-checker "http://pannous.github.io/hieros/Home" -ro --get |gv 400|gv "─OK─"