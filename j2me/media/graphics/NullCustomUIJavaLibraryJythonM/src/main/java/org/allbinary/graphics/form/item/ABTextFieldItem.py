# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.item.ABTextItem import ABTextItem


@java_inherited_overloads
class ABTextFieldItem(ABTextItem):
    def _java_defaults(self):
        vars(self).setdefault("font", None)

    def _init_fields(self):
        if "font" not in vars(self): self.font = None
    

    @java_hints(canvas="Canvas", visitor="Visitor", label="str", value="str", maxSize="int", layout="int", altText="str", font="Font", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, canvas, visitor, label, value, maxSize, layout, altText, font, backgroundBasicColor, foregroundBasicColor):
        ABTextFieldItem._java_defaults(self)
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        super(ABTextFieldItem, self).__init__(label, layout, altText, backgroundBasicColor, foregroundBasicColor)
        ABTextFieldItem._init_fields(self)
        self.font = font
    

    def getLabel(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(label="str")
    def setLabel(self, label):
        pass
    

    def getString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(string="str")
    def setString(self, string):
        pass
    

    @java_hints(state="bool")
    def setFocus(self, state):
        pass
    

    def getFontHeight(self):
        return self.font.getHeight()
    

    @java_hints(basicColor="BasicColor")
    def setBackgroundBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    @java_hints(basicColor="BasicColor")
    def setForegroundBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Font import Font
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.visitor.Visitor import Visitor


