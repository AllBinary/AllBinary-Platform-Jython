# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


@java_inherited_overloads
class CustomCustomItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ABCustomItem, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
    

    def __init__(self, label, backgroundBasicColor, foregroundBasicColor):
        CustomCustomItem._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(CustomCustomItem, self).__init__(label, backgroundBasicColor, foregroundBasicColor)
        CustomCustomItem._init_fields(self)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor


