# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.graphics.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class PaintableComposite(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("paintableArray", None)

    def _init_fields(self):
        if "paintableArray" not in vars(self): self.paintableArray = None
    

    @java_hints(paintableArray="list[PaintableInterface]")
    def __init__(self, paintableArray):
        PaintableComposite._java_defaults(self)
        super(PaintableComposite, self).__init__()
        PaintableComposite._init_fields(self)
        self.paintableArray = paintableArray
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        for index in range((_jw if [_jw for _jw in (len(self.paintableArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.paintableArray[index].paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        for index in range((_jw if [_jw for _jw in (len(self.paintableArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.paintableArray[index].paintThreed(graphics)
# from javax.microedition.lcdui.Graphics import Graphics


