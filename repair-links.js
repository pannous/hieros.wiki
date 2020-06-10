#!/usr/bin/env node
require('/me/dev/js/extensions.js')()

files=list_files("*.md") 
// console.log(files)
docs=files.map(x=>x.replace(".md",""))

for(f of files){
	if(empty(f)||isDir(f))continue 
	text=read_text(f)
 text=text.replace(/\s*$/,"  ")
 text=text.replace(/<>/g,"⇔")
 text=text.replace(/<-/g,"⇦")
 text=text.replace(/->/g,"⇨")
 text=text.replace(/~/g,"⋍")
 text=text.replace(/^  $/g,"")
 text=text.replace(/-⇨/g,"-->") // fix back
	text=text.replace(/\[\[([^\]]+?)\]\]/g,"[$1]($1)")  // no textile links :(
	text=text.replace(/\s*\~\s*/g," ~ ")  // no ~strikethroughs!~
// other replace's done by fix-wiki.sh
	for(g of docs)
		text=text.replace(new RegEx("\\("+g+"\\)","gi"),"("+g+")") //?
	write(f,text)
}

// broken-link-checker "http://pannous.github.io/hieros/Home" -ro --get |gv 400|gv "─OK─"