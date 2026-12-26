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
# package org.allbinary.game.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud


#super.paint(graphics, positionString, currentPostString, offset2, offset);
@java_inherited_overloads
class PositionWidget(BasicHud):
    def _java_defaults(self):
        vars(self).setdefault("position", 0)
        vars(self).setdefault("positionString", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if "position" not in vars(self): self.position = 0
        self.positionString = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(position="int", location="int", direction="int", basicColor="BasicColor")
    def __init__(self, position, location, direction, basicColor):
        PositionWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(PositionWidget, self).__init__(location, direction, 2, basicColor)
        PositionWidget._init_fields(self)
        self.updateMaxHeight = 10
        self.updateMaxWidth = 40
    

    def get(self):
        return self.position
    

    @java_hints(position="int")
    def set(self, position):
        self.position = position
        self.positionString = PositionWidget.toString(self.get())
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(PositionWidget, self), "paintString", graphics, self.positionString)
    

    @staticmethod
    @java_hints(position="int")
    def toString(position):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(java_str(position))
        if position == 1:
            stringBuffer.append("st")
        elif position == 2:
            stringBuffer.append("nd")
        elif position == 3:
            stringBuffer.append("rd")
        else:
            stringBuffer.append("th")
        return unicode(stringBuffer)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.graphics.color.BasicColor import BasicColor


