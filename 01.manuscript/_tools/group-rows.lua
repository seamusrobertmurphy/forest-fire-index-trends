-- A table row whose first cell is all italic and whose other cells are empty is a group line,
-- and it is set across the whole table, in Word and in HTML alike.
function Table(tbl)
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.body) do
      local first, others = row.cells[1], 0
      for i = 2, #row.cells do others = others + #row.cells[i].contents end
      local block = first.contents[1]
      if #row.cells > 1 and others == 0 and #first.contents == 1 and block.content
         and #block.content == 1 and block.content[1].t == "Emph" then
        first.col_span = #row.cells
        row.cells = { first }
      end
    end
  end
  return tbl
end
