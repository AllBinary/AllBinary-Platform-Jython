# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable


@java_inherited_overloads
class MultiSelectPaintable(SelectionHudPaintable):
    def _java_defaults(self):
        vars(self).setdefault("rootNameList", None)
        vars(self).setdefault("totalCharArray", None)
        vars(self).setdefault("rootNamesString", None)
        vars(self).setdefault("TOTAL", None)
        vars(self).setdefault("backgroundColor", 0)
        vars(self).setdefault("totalWidth", 0)
        vars(self).setdefault("textLine2Y", 0)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.rootNameList = BasicArrayListD()
        self.totalCharArray = NullUtil.getInstance().NULL_CHAR_ARRAY
        self.rootNamesString = StringUtil.getInstance().EMPTY_STRING
        self.TOTAL = "Total Selected: "
        self.backgroundColor = int(BasicColorFactory.getInstance().GREY)
        if "totalWidth" not in vars(self): self.totalWidth = 0
        if "textLine2Y" not in vars(self): self.textLine2Y = 0
    

    def __init__(self):
        MultiSelectPaintable._java_defaults(self)
        super(MultiSelectPaintable, self).__init__()
        MultiSelectPaintable._init_fields(self)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(MultiSelectPaintable, self), "updateMeasurement", graphics)
        font = graphics.getFont()
        self.totalWidth = font.stringWidth(self.TOTAL)
        self.textLine2Y = (self.y + font.getHeight())
    

    def update(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.clear()
        size = list_.size()
        self.totalCharArray = self.getPrimitiveLongUtil().getCharArray(size)
        for index in range(list_.size() - 1, 0 - 1, -1):
            rtsLayer = list_.get(index)
            if not (self.rootNameList.contains(rtsLayer.getRootName())):
                self.rootNameList.add(rtsLayer.getRootName())
        COMMA_SEP = CommonSeps.getInstance().COMMA_SEP
        stringBuffer = StringMaker()
        for index in range(self.rootNameList.size() - 1, 0 - 1, -1):
            rootName = self.rootNameList.get(index)
            stringBuffer.append(rootName)
            if index != 0:
                stringBuffer.append(COMMA_SEP)
        self.rootNamesString = unicode(stringBuffer)
    

    def clear(self):
        self.rootNameList.clear()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.setColor(self.backgroundColor)
        graphics.drawRect(self.getX(), self.y, self.getWidth(), self.getHeight())
        graphics.setColor(self.getColor())
        graphics.drawString(self.TOTAL, self.textX, self.y, 0)
        graphics.drawChars(self.totalCharArray, 0, self.getPrimitiveLongUtil().getCurrentTotalDigits(), self.textX + self.totalWidth, self.y, 0)
        graphics.drawString(self.rootNamesString, self.textX, self.textLine2Y, 0)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil


