#!/usr/bin/env node
require('/me/dev/js/extensions.js')()
file="../abc.txt"
vocab=lines("../my_egyptian_dictionary.csv")
gardiner=csv("../abc/gardiner.csv")
for(item of gardiner){
	gard  = item.GA
	glyph =  item.G
	short = item.shows
	if(!short)continue 
	if(short.match("/"))continue 
	if(!file_exists(short+".md"))
			write(short+".md","["+glyph+"]("+glyph+")")
		// console.log(short,glyph)
		// if(file_exists(glyph+".md")){
  // '0': 'GA',
  // '1': 'G',
  // '2': 'shows',
  // '3': 'short',
  // '4': 'english',
  // '5': 'see / vs',
  // '6': 'speak',
  // '7': 'prove',
  // '8': 'gardiner path',
}
if(0>1)
for(line of lines(file)){
		line=line.replace(/	/g," ")
		line=line.replace(/  /g," ")
		line=line.replace(/\t/g," ")
		text = line.replace(/[\u{13000}-\u{1342E}]+/gu,'')
		glyphs = line.replace(/[\u0021-\u13000]+/gu,'').trim()
		glyph=glyphs[0]+glyphs[1]
		if(!glyph)continue 
		gard = text.split(" ")[0]
		if(!gard.match(/\w+\d+/))continue 
		gard=gard.replace(/[^\w]/g,'')
		// console.log(glyph)
		// console.log(ga)
		console.log(gard,"["+glyph+"]("+glyph+")")
		// if(!file_exists(gard+".md"))
			// write(gard+".md","["+glyph+"]("+glyph+")")
			if(file_exists(gard+".md"))
			sys(`mv ${gard+".md"} gardinger`)
		// if(!file_exists(glyph+".md"))
			// write(glyph+".md",glyph+"  \n"+line)

		if(file_exists(glyph+".md")){
			// glyph+".md"
			// console.log(vocab.grep(glyph).join(" \n"))
			good=vocab.grep(glyph).grep("\\+\\+")
			clean=good.join(" \n").replace(/\+/g,"").replace(/EN.?DE/g,'').replace(/!/g,"").replace(/QED/g,'')
			// clean=clean.replace(/|/g,"/").replace(/;/g,"|")
			// clean=clean.replace(/\s+/g,' ')
			clean=clean.replace(/  /g,' ')
			header=`\n\nvocabulary
			hieroglyphs|transcript|translation|cognate / memo / comments
			-----------|----------|-----------|-----------\n`
			// append(glyph+".md",header+clean)
			// append(glyph+".md","\n\nvocabulary \n```\n"+clean+"```\n")
		// console.log(glyph+".md",header+clean)
		// console.log(vocab.grep(glyph).join(" \n").map(l=>l.replace(/;/g,"\t")))
	}
	// exit()


}

