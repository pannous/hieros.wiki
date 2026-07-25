# Converts [[Target]] and [[Target|Label]] wiki-style links (used throughout
# this content, e.g. "-[[𓍘]]" or "[[Adjectives]]") into real links to the
# matching page, resolved by basename (filename without extension) -- exact
# match preferred, case-insensitive match as fallback (so e.g. [[preposition]]
# still finds Preposition.md). Runs before markdown conversion, so it just
# rewrites the raw source into standard markdown link syntax and lets the
# normal converter handle the rest.
#
# Targets with no matching page are wrapped in a "wikilink-missing" span
# (styled as a red link in assets/main.scss) instead of becoming a dead
# link, so pages that don't exist yet are visible at a glance.

WIKILINK_REGEX = /\[\[([^\]|]+)(?:\|([^\]]*))?\]\]/.freeze

def wikilink_index(site)
  site.data["__wikilink_index"] ||= begin
    exact = {}
    ci = {}
    site.pages.each do |page|
      name = page.basename
      next if name.nil? || name.empty?

      href = File.join(site.config["baseurl"].to_s, page.url)
      exact[name] ||= href
      ci[name.downcase] ||= href
    end
    { :exact => exact, :ci => ci }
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

    href = index[:exact][target] || index[:ci][target.downcase]
    if href
      "[#{label}](#{href})"
    else
      %(<span class="wikilink-missing" title="page not created yet">#{label}</span>)
    end
  end
end
