# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


@java_inherited_overloads
class ABCustomImageItem(ABCustomItem):
    def _java_defaults(self):
        vars(self).setdefault("yOffset", 0)

    def _init_fields(self):
        self.yOffset = 0
    

    def __init__(self, label, image, layout, altText, basicColor, yOffset):
        ABCustomImageItem._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ABCustomImageItem, self).__init__(label, basicColor, basicColor)
        ABCustomImageItem._init_fields(self)
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        return NullImage.NULL_IMAGE
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.color.BasicColor import BasicColor


