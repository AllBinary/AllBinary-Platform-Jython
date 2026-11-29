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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DrawStringUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.anchor = Anchor.TOP_LEFT

    def __init__(self):
        DrawStringUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DrawStringUtil.instance
    

    def drawCenterString(self, graphics, string, offset, length, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        width = (graphics.getFont().substringWidth(string, offset, length) >> 1)
        try:
            graphics.drawSubstring(string, offset, length, x - width, y, self.anchor)
        except Exception as e:
            PreLogUtil.put(unicode(StringMaker().append("Exception: stringLength: ").appendint(len(string)).append(" offset: ").appendint(offset).append(" currentLength: ").appendint(length)), self, "drawCenterString")
    

    def drawCenterStrings(self, graphics, stringArray, maxWidth, charHeight, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        extraLines = 0
        for index in range(0, len(stringArray)):
            string = stringArray[index]
            if string != self.EMPTY_STRING:
                width = graphics.getFont().stringWidth(string)
                minTotalLines = 1
                if width > maxWidth:
                    minTotalLines = (int(width / maxWidth)) + 1
                linePortion = int(len(string) / minTotalLines)
                offset = 0
                currentLength = linePortion
                size = len(string)
                while offset < size:
                    if offset + currentLength > size:
                        currentLength = size - offset
                    if offset + currentLength != size:
                        while currentLength > 0 and stringArray[index].charAt(offset + currentLength) != ' ':
                            currentLength -= 1
                        if currentLength <= 4:
                            currentLength = linePortion
                    extraLines = extraLines + 1
                    self.drawCenterString(graphics, string, offset, currentLength, x, y + ((index + (extraLines - 1)) * charHeight))
                    offset = offset + currentLength
                    currentLength = linePortion
                extraLines -= 1
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _DrawStringUtil_instance():
    return DrawStringUtil()

lazy_static(DrawStringUtil, "instance", _DrawStringUtil_instance)

