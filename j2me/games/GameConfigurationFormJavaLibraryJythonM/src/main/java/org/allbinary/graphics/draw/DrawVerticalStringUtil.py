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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DrawVerticalStringUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.anchor = Anchor.TOP_LEFT
        if "charHeight" not in vars(self): self.charHeight = 0
        if "offsetY" not in vars(self): self.offsetY = 0
        self.offsetXArray = NullUtil.getInstance().NULL_INT_ARRAY

    def __init__(self):
        DrawVerticalStringUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DrawVerticalStringUtil.instance
    

    @java_hints(graphics="Graphics", string="str")
    def updateMeasurement(self, graphics, string):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.animation.text.TextAnimation import TextAnimation
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        openGLFeatureUtil = OpenGLFeatureUtil.getInstance()
        font = graphics.getFont()
        self.charHeight = font.getHeight()
        self.offsetY = 0
        isExact = not (java_predicate(TextAnimation, "isFontTextureOffset"))
        if isExact:
            pass
        elif java_predicate(J2MEUtil, "isHTML"):
            self.charHeight = self.charHeight + 1 if self.charHeight <= 2147483646 else self.charHeight - 4294967295
        elif java_predicate(openGLFeatureUtil, "isAnyThreed"):
            self.charHeight = self.charHeight + 2 if self.charHeight <= 2147483645 else self.charHeight - 4294967294
            if java_predicate(AndroidUtil, "isAndroid"):
                pass
            else:
                self.offsetY = (_jw if [_jw for _jw in (2 + (java_idiv((_jw if [_jw for _jw in (self.charHeight * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 3)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        size = len(string)
        aChar = '\0'
        offsetXArray = [0] * (size)
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            aChar = string[index]
            if isExact:
                offsetXArray[index] = -font.charWidth(aChar) >> 1
            elif java_predicate(openGLFeatureUtil, "isAnyThreed"):
                offsetXArray[index] = java_divide(font.charWidth(aChar), 2)
        self.offsetXArray = offsetXArray
    

    @java_hints(graphics="Graphics", string="str", x="int", y="int", anchor="int")
    def paintVerticle(self, graphics, string, x, y, anchor):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(string)
        aChar = '\0'
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            aChar = string[index]
            graphics.drawChar(aChar, (_jw if [_jw for _jw in (x + self.offsetXArray[index],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + (self.charHeight * index) + self.offsetY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), anchor)
    

    @java_hints(graphics="Graphics", string="str", offset="int", length="int", x="int", y="int")
    def drawCenterString(self, graphics, string, offset, length, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        width = (graphics.getFont().substringWidth(string, offset, length) >> 1)
        try:
            graphics.drawSubstring(string, offset, length, (_jw if [_jw for _jw in (x - width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, self.anchor)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.put(unicode(StringMaker().append("Exception: stringLength: ").appendint(len(string)).append(" offset: ").appendint(offset).append(" currentLength: ").appendint(length)), self, "drawCenterString")
    

    @java_hints(graphics="Graphics", stringArray="list[str]", maxWidth="int", x="int", y="int")
    def drawCenterStrings(self, graphics, stringArray, maxWidth, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        extraLines = 0
        for index in range(0, len(stringArray)):
            string = stringArray[index]
            if string != self.EMPTY_STRING:
                width = graphics.getFont().stringWidth(string)
                minTotalLines = 1
                if width > maxWidth:
                    minTotalLines = (_jw if [_jw for _jw in ((java_idiv(width, maxWidth)) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                linePortion = java_idiv(len(string), minTotalLines)
                offset = 0
                currentLength = linePortion
                size = len(string)
                while offset < size:
                    if (_jw if [_jw for _jw in (offset + currentLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > size:
                        currentLength = (_jw if [_jw for _jw in (size - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    if (_jw if [_jw for _jw in (offset + currentLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) != size:
                        while currentLength > 0 and stringArray[index][(_jw if [_jw for _jw in (offset + currentLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)] != ' ':
                            currentLength = currentLength - 1 if currentLength != -2147483648 else 2147483647
                        if currentLength <= 4:
                            currentLength = linePortion
                    self.drawCenterString(graphics, string, offset, currentLength, x, (_jw if [_jw for _jw in (y + ((index + ([extraLines for extraLines in (extraLines + 1,)][0] - 1 if extraLines < 1073741823 else ([extraLines for extraLines in (extraLines + 1,)][0] - 1 if extraLines != 2147483647 else [extraLines for extraLines in (-2147483648,)][0] + 4294967295))) * self.charHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    offset = (_jw if [_jw for _jw in (offset + currentLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    currentLength = linePortion
                extraLines = extraLines - 1 if extraLines != -2147483648 else 2147483647
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.animation.text.TextAnimation import TextAnimation
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _DrawVerticalStringUtil_instance():
    return DrawVerticalStringUtil()

lazy_static(DrawVerticalStringUtil, "instance", _DrawVerticalStringUtil_instance)

