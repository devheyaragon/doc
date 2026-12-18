-- The diagram (an image alone in its paragraph) and the line after it on a landscape page of its own, as in the
-- earlier PDFs: a sidewaysfigure float (the text goes on), and that page marked /Rotate 90 so viewers show it upright.
function Blocks(blocks)
  local out, i = {}, 1
  while i <= #blocks do
    local b = blocks[i]; local src
    if b.t == 'Figure' then
      pandoc.walk_block(b, {Image = function(im) src = im.src end})
    elseif b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Image' then
      src = b.content[1].src
    end
    if src then
      out[#out+1] = pandoc.RawBlock('latex', '\\begin{sidewaysfigure}\\centering\\special{pdf:put @thispage << /Rotate 90 >>}\\includegraphics[width=9in]{' .. src .. '}\\par\\vspace{1em}')
      if blocks[i+1] then out[#out+1] = blocks[i+1]; i = i + 1 end
      out[#out+1] = pandoc.RawBlock('latex', '\\end{sidewaysfigure}')
    else
      out[#out+1] = b
    end
    i = i + 1
  end
  return out
end
