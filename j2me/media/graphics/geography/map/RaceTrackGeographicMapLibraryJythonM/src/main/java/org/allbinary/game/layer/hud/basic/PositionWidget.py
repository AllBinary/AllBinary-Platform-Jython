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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    

    def __init__(self, position, location, direction, basicColor):
        PositionWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(PositionWidget, self).__init__(location, direction, 2, basicColor)
        PositionWidget._init_fields(self)
        self.updateMaxHeight = 10
        self.updateMaxWidth = 40
    

    def get(self):
        return self.position
    

    def set(self, position):
        self.position = position
        self.positionString = PositionWidget.toString(self.get())
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(PositionWidget, self), "paintString", graphics, self.positionString)
    

    @staticmethod
    def toString(position):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(position))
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


