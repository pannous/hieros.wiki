# Converts [[Target]] and [[Target|Label]] wiki-style links (used throughout
# this content, e.g. "-[[𓍘]]" or "[[Adjectives]]") into real links to the
# matching page, resolved by exact basename match (filename without
# extension). Runs before markdown conversion, so it just rewrites the raw
# source into standard markdown link syntax and lets the normal converter
# handle the rest.
#
# Targets with no matching page are left untouched (no dead links created).

WIKILINK_REGEX = /\[\[([^\]|]+)(?:\|([^\]]*))?\]\]/.freeze

def wikilink_index(site)
  site.data["__wikilink_index"] ||= begin
    index = {}
    site.pages.each do |page|
      name = page.basename
      next if name.nil? || name.empty?

      index[name] ||= File.join(site.config["baseurl"].to_s, page.url)
    end
    index
  end
end

Jekyll::Hooks.register [:pages, :documents], :pre_render do |item|
  site = item.site
  index = wikilink_index(site)
  next unless item.content&.include?("[[")

  item.content = item.content.gsub(WIKILINK_REGEX) do
    target = Regexp.last_match(1).to_s.strip
    label = Regexp.last_match(2)
    label = label && !label.strip.empty? ? label.strip : target

    href = index[target]
    href ? "[#{label}](#{href})" : Regexp.last_match(0)
  end
end
