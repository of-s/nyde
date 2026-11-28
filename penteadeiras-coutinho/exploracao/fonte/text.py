from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os; F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts")+"/"
FONTS={'serif':F+'Cormorant-500.ttf','script':F+'PinyonScript-Regular.ttf','sans':F+'Jost-400.ttf'}
_c={}
def text_path(s,font,size,track=0.0,kern=True):
    """returns (d, width, (ymin,ymax)) baseline at y=0, x from 0"""
    f=_c.setdefault(font,TTFont(FONTS[font]))
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; sc=size/upm
    hmtx=f['hmtx']
    # simple kerning via GPOS skipped; tracking applied
    pen=SVGPathPen(gs); x=0; bp=BoundsPen(gs)
    for i,ch in enumerate(s):
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(sc,0,0,-sc,x,0)); gs[g].draw(tp)
        tb=TransformPen(bp,(sc,0,0,-sc,x,0)); gs[g].draw(tb)
        x+=hmtx[g][0]*sc + (track*size if i<len(s)-1 else 0)
    b=bp.bounds
    return pen.getCommands(), x, b
