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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


#AndroidToJ2ME
@java_inherited_overloads
class AboutPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("ABOUT", None)
        vars(self).setdefault("info", None)
        vars(self).setdefault("developers", None)
        vars(self).setdefault("paintableArray", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("charHeight", 0)
        vars(self).setdefault("aboutBeginWidth", 0)
        vars(self).setdefault("infoBeginWidth", None)
        vars(self).setdefault("developersBeginWidth", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.ABOUT = CanvasStrings.getInstance().ABOUT
        if "info" not in vars(self): self.info = None
        if "developers" not in vars(self): self.developers = None
        self.paintableArray = [self]
        self.myFontProcessor = UpdateMyFontProcessor(self)
        if "charHeight" not in vars(self): self.charHeight = 0
        if "aboutBeginWidth" not in vars(self): self.aboutBeginWidth = 0
        if "infoBeginWidth" not in vars(self): self.infoBeginWidth = None
        if "developersBeginWidth" not in vars(self): self.developersBeginWidth = None
        self.anchor = Anchor.TOP_LEFT
    

    @staticmethod
    @java_hints(info="list[str]", developers="list[str]")
    def getInstance(info, developers):
        return AboutPaintable(info, developers)
    

    @java_hints(info="list[str]", developers="list[str]")
    def __init__(self, info, developers):
        AboutPaintable._java_defaults(self)
        super(AboutPaintable, self).__init__()
        AboutPaintable._init_fields(self)
        self.info = info
        self.infoBeginWidth = [0] * (len(self.info))
        self.developers = developers
        self.developersBeginWidth = [0] * (len(self.developers))
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.charHeight = font.getHeight()
        self.aboutBeginWidth = (font.stringWidth(self.ABOUT) >> 1)
        infoSize = len(self.info)
        for index in range(0, infoSize):
            self.infoBeginWidth.__setitem__(index, (font.stringWidth(self.info[index]) >> 1))
        size = len(self.developers)
        for index in range(0, size):
            self.developersBeginWidth.__setitem__(index, (font.stringWidth(self.developers[index]) >> 1))
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def getPaintableArrayInstance(self):
        return self.paintableArray
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        halfWidth = self.displayInfoSingleton.getLastHalfWidth()
        graphics.drawString(self.ABOUT, (_jw if [_jw for _jw in (halfWidth - self.aboutBeginWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (2 * self.charHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
        infoSize = len(self.info)
        for index in range(0, infoSize):
            graphics.drawString(self.info[index], (_jw if [_jw for _jw in (halfWidth - self.infoBeginWidth[index],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in ((4 + index) * self.charHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
        size = len(self.developers)
        for index in range(0, size):
            graphics.drawString(self.developers[index], (_jw if [_jw for _jw in (halfWidth - self.developersBeginWidth[index],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in ((5 + infoSize + index) * self.charHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor


