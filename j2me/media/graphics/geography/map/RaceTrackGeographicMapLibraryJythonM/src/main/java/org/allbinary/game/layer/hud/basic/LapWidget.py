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


@java_inherited_overloads
class LapWidget(BasicHud):
    def _java_defaults(self):
        vars(self).setdefault("LAP_STR", None)
        vars(self).setdefault("OF_STR", None)
        vars(self).setdefault("string", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.LAP_STR = "Lap "
        self.OF_STR = " of "
        self.string = StringUtil.getInstance().EMPTY_STRING
    

    def __init__(self, location, direction, basicColor):
        LapWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(LapWidget, self).__init__(location, direction, 2, basicColor)
        LapWidget._init_fields(self)
        self.updateMaxHeight = 15
        self.updateMaxWidth = 40
    

    def update(self, lapInfo):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.layer.hud.LapInfo import LapInfo
        stringBuffer = StringMaker()
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(self.LAP_STR)
        stringBuffer.appendint(int(lapInfo.getCurrentLap()))
        stringBuffer.append(self.OF_STR)
        stringBuffer.appendint(int(lapInfo.getTotalLaps()))
        self.string = unicode(stringBuffer)
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LapWidget, self), "paintString", graphics, self.string)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.game.layer.hud.LapInfo import LapInfo
# from org.allbinary.graphics.color.BasicColor import BasicColor


