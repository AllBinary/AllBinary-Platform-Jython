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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class TouchButtonsMappingPaintable(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("foregroundColor", 0)
        vars(self).setdefault("paintableTable", None)
        vars(self).setdefault("touchButtonLocationHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "foregroundColor" not in vars(self): self.foregroundColor = 0
        self.paintableTable = [[None] * (0) for _ in range(0)]
        self.touchButtonLocationHelper = TouchButtonLocationHelper()
    

    @java_hints(basicColor="BasicColor")
    def __init__(self, basicColor):
        TouchButtonsMappingPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TouchButtonsMappingPaintable, self).__init__()
        TouchButtonsMappingPaintable._init_fields(self)
        self.foregroundColor = int(basicColor)
        self.init()
    

    def init(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.paintableTable = self.createPaintableTable()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "updateRectangle", e)
    

    # throws Exception
    def createPaintableTable(self):
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        from ab.org.allbinary.input.motion.button.TouchButton import TouchButton
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonBlankResource import TouchButtonBlankResource
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        totalColumns = self.touchButtonLocationHelper.getTotalColumns()
        totalRows = self.touchButtonLocationHelper.getTotalRows()
        paintableTable = [[None] * (totalRows) for _ in range(totalColumns)]
        cellPositionFactory = CellPositionFactory.getInstance()
        commonButtons = CommonButtons.getInstance()
        for index in range((_jw if [_jw for _jw in (totalColumns - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            for rowIndex in range((_jw if [_jw for _jw in (totalRows - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                self.paintableTable[index].__setitem__(rowIndex, TouchButton.createButton(BasicTouchInputFactory.getInstance().NONE, TouchButtonBlankResource.getInstance(), commonButtons.NORMAL_BUTTON, cellPositionFactory.getInstanceColRow(index, rowIndex), self.touchButtonLocationHelper.getColumnsRemainderHalf(), self.touchButtonLocationHelper.getRowsRemainderHalf()))
        return paintableTable
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        totalColumns = self.touchButtonLocationHelper.getTotalColumns()
        totalRows = self.touchButtonLocationHelper.getTotalRows()
        for index in range((_jw if [_jw for _jw in (totalColumns - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            for rowIndex in range((_jw if [_jw for _jw in (totalRows - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                self.paintableTable[index][rowIndex].paint(graphics)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper


