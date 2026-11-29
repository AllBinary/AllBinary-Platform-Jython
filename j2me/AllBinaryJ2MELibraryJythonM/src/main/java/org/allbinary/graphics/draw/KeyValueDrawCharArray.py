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
# package org.allbinary.graphics.draw

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


class KeyValueDrawCharArray(UpdateMyFontInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.myFontProcessor = UpdateMyFontProcessor(self)
        if "LABEL" not in vars(self): self.LABEL = None
        if "labelX" not in vars(self): self.labelX = 0
        if "valueX" not in vars(self): self.valueX = 0
        self.value = CharArrayFactory.getInstance().getZeroCharArray()
        if "len_" not in vars(self): self.len_ = 0
    

    def __init__(self, label, x):
        KeyValueDrawCharArray._init_fields(self)
        self.LABEL = label
        self.labelX = x
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        labelWidth = graphics.getFont().stringWidth(self.LABEL) - len(self.LABEL)
        self.valueX = labelWidth + self.labelX
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def paint(self, graphics, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.drawString(self.LABEL, self.labelX, y, 0)
        graphics.drawChars(self.value, 0, self.len_, self.valueX, y, 0)
    

    def update(self, value, len_):
        self.value = value
        self.len_ = len_
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor


