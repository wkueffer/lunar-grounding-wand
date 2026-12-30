# crew step, short caption lines for print, long text for the plate, likely/low/high seconds (rev3-spec.md section 4, rev5-spec.md section 2)
STEPS=[
 ('Draw','Stand back|0.3 m. Peel|the wand out|sideways','Stand 0.3 m back from the mark, amber light on. Open the flap, take the grip, peel the wand out and level it.',7,3,16),
 ('Push','Aim at flare,|step to the|mark, push|to a click','Aim at the white flare, step to the mark as the wand goes in, push until it clicks. Free hand down.',6,3,16),
 ('Hold','Count six.|Green light|and meter LOW:|done','Count six. Then green light and tone, with the meter in the grip at LOW, means done. Not green by ten: other wand, other cup.',7,6,11),
 ('Rail','Put the free|hand on|the rail','Put the free hand on the rail.',1,1,3),
 ('Pull out','Step back,|pull straight|out, hand still|on the rail','Step back 0.3 m and pull the wand straight out. The free hand stays on the rail.',2,1,4),
 ('Stow','Wand and|lead in clips,|close flap','Lay the wand and lead back in their clips and close the flap.',4,2,20),
 ('Climb','Climb with|one hand|on the rail','Climb, one hand on the rail.',None,None,None)]
MARGIN=(2,1,5)
TOTAL=tuple(sum(s[i] for s in STEPS if s[i] is not None)+MARGIN[j] for j,i in enumerate((3,4,5)))
assert TOTAL==(29,17,75)
