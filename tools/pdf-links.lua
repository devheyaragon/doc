-- Links between the guides (name.md, name.de.md#part) point to the PDF next to this one, as web links.
-- "./" is needed: without it Chrome takes "name.de.pdf" for a web address (http://name.de.pdf).
-- \guidelink (build-guide-pdfs.sh) instead of \href: for a .pdf, \href makes an "open file" action, not a web link.
-- The part after "#" is dropped: it is not a target in the other PDF.
function Link(el)
  local name = el.target:match("^([%w%-%.]+)%.md$") or el.target:match("^([%w%-%.]+)%.md#.*$")
  if not name then return nil end
  local out = pandoc.List({pandoc.RawInline("latex", "\\guidelink{./" .. name .. ".pdf}{")})
  out:extend(el.content)
  out:insert(pandoc.RawInline("latex", "}"))
  return out
end
