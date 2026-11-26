#!/usr/bin/env python3
import sys, typst
typst.compile(sys.argv[1], output=sys.argv[2], font_paths=[__file__.rsplit("/",1)[0] + "/tipografias/estaticas"])
